using Trailhead.Rentals;
using Xunit;

namespace Trailhead.Solutions.Ch14;

/// <summary>
/// The pricing cases the starting tests leave out. Expected values were worked out by hand from the
/// rules and match contract/pricing_cases.json where the contract has the same case. They are the
/// same values as the Python solution (solutions/ch14/test_pricing_complete.py).
/// </summary>
public class PricingBoundaryTests
{
    private static readonly DateOnly Start = new(2027, 3, 1);

    private static Quote Price(string item, int days, bool member = false) =>
        Pricing.GetQuote(item, Start, Start.AddDays(days), member);

    // ---- weekly discount boundary: 6, 7 and 8 days ----

    [Theory]
    [InlineData(6, "108.00", "0.00", "108.00")]
    [InlineData(7, "126.00", "18.90", "107.10")]
    [InlineData(8, "144.00", "21.60", "122.40")]
    public void WeeklyDiscountStartsAtSevenDays(int days, string subtotal, string discount, string total)
    {
        Assert.Equal(new Quote("tent", days, decimal.Parse(subtotal, Inv), decimal.Parse(discount, Inv), decimal.Parse(total, Inv)), Price("tent", days));
    }

    // ---- maximum length boundary: 30 and 31 days ----

    [Fact]
    public void ThirtyDaysIsAllowed()
    {
        Assert.Equal(new Quote("tent", 30, 540.00m, 81.00m, 459.00m), Price("tent", 30));
    }

    [Fact]
    public void ThirtyOneDaysIsTooLong()
    {
        var ex = Assert.Throws<PricingException>(() => Price("tent", 31));
        Assert.Equal("TOO_LONG", ex.Code);
        Assert.Contains("30", ex.Message);
    }

    // ---- minimum length boundary: 0 days and 1 day ----

    [Fact]
    public void OneDayIsTheShortestRental()
    {
        Assert.Equal(9.00m, Price("backpack", 1).Total);
    }

    [Theory]
    [InlineData(0)]
    [InlineData(-1)]
    [InlineData(-4)]
    public void ReturnOnOrBeforeTheStartDateIsInvalid(int days)
    {
        var ex = Assert.Throws<PricingException>(() => Price("tent", days));
        Assert.Equal("INVALID_DATES", ex.Code);
    }

    // ---- discounts do not stack ----

    [Fact]
    public void MemberShortRentalGetsTenPercent()
    {
        var q = Price("tent", 6, member: true);
        Assert.Equal(10.80m, q.Discount);
        Assert.Equal(97.20m, q.Total);
    }

    [Fact]
    public void MemberAndWeeklyTakeTheLargerDiscountOnly()
    {
        var q = Price("kayak", 10, member: true);
        Assert.Equal(425.00m, q.Subtotal);
        Assert.Equal(63.75m, q.Discount);            // 15%, the larger one
        Assert.NotEqual(106.25m, q.Discount);        // not 15% + 10%
        Assert.NotEqual(100.94m, q.Discount);        // not 15% and then 10% of the rest
        Assert.Equal(361.25m, q.Total);
    }

    [Fact]
    public void MemberChangesNothingOnceTheWeeklyDiscountApplies()
    {
        Assert.Equal(Price("kayak", 7, member: false), Price("kayak", 7, member: true));
    }

    // ---- rounding half up (away from zero), to the cent ----

    [Fact]
    public void DiscountMidpointRoundsUp()
    {
        // stove, 1 day, member: 6.25 * 0.10 = 0.625. Half up gives 0.63; Math.Round's default (to even) gives 0.62.
        Assert.Equal(new Quote("stove", 1, 6.25m, 0.63m, 5.62m), Price("stove", 1, member: true));
        Assert.Equal(0.62m, Math.Round(0.625m, 2));
    }

    [Fact]
    public void DiscountBelowTheMidpointRoundsDown()
    {
        // stove, 7 days: 43.75 * 0.15 = 6.5625, which rounds to 6.56.
        Assert.Equal(new Quote("stove", 7, 43.75m, 6.56m, 37.19m), Price("stove", 7));
    }

    // ---- error codes ----

    [Fact]
    public void UnknownItemCodeAndMessage()
    {
        var ex = Assert.Throws<PricingException>(() => Price("canoe", 1));
        Assert.Equal("UNKNOWN_ITEM", ex.Code);
        Assert.Contains("canoe", ex.Message);
    }

    [Fact]
    public void ItemNamesAreCaseSensitive()
    {
        Assert.Equal("UNKNOWN_ITEM", Assert.Throws<PricingException>(() => Price("Tent", 1)).Code);
    }

    [Fact]
    public void UnknownItemIsReportedBeforeInvalidDates()
    {
        Assert.Equal("UNKNOWN_ITEM", Assert.Throws<PricingException>(() => Price("canoe", 0)).Code);
    }

    [Fact]
    public void RentalDaysDoesNotChargeTheReturnDate()
    {
        Assert.Equal(1, Pricing.RentalDays(new DateOnly(2027, 3, 1), new DateOnly(2027, 3, 2)));
        Assert.Equal(3, Pricing.RentalDays(new DateOnly(2027, 2, 27), new DateOnly(2027, 3, 2)));   // 2027 is not a leap year
        Assert.Equal(4, Pricing.RentalDays(new DateOnly(2028, 2, 27), new DateOnly(2028, 3, 2)));   // 2028 is
    }

    // ---- properties that must hold for every valid input ----

    [Theory]
    [InlineData(false)]
    [InlineData(true)]
    public void InvariantsForEveryItemAndLength(bool member)
    {
        foreach (var (item, rate) in Pricing.DailyRates)
        {
            for (var days = 1; days <= Pricing.MaxRentalDays; days++)
            {
                var q = Price(item, days, member);
                Assert.Equal(days, q.Days);
                Assert.Equal(rate * days, q.Subtotal);
                Assert.Equal(q.Subtotal - q.Discount, q.Total);
                Assert.InRange(q.Discount, 0m, q.Subtotal * Pricing.WeeklyDiscount + 0.01m);
                if (days < 7 && !member)
                {
                    Assert.Equal(0m, q.Discount);
                }
            }
        }
    }

    private static readonly System.Globalization.CultureInfo Inv = System.Globalization.CultureInfo.InvariantCulture;
}
