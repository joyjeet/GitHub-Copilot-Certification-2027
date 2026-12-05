using System.Globalization;
using Trailhead.Rentals;
using Xunit;

namespace Trailhead.Solutions.Ch14;

/// <summary>Late fee: 1.5 times the daily rate for each late day, rounded half up to the cent.</summary>
public class LateFeeTests
{
    [Theory]
    [InlineData("tent", 0, "0.00")]        // returned on time
    [InlineData("tent", 1, "27.00")]       // 18.00 * 1.5
    [InlineData("tent", 2, "54.00")]
    [InlineData("kayak", 1, "63.75")]      // 42.50 * 1.5
    [InlineData("backpack", 3, "40.50")]   // 9.00 * 1.5 * 3
    [InlineData("stove", 1, "9.38")]       // 6.25 * 1.5 = 9.375, half up
    [InlineData("stove", 3, "28.13")]      // 28.125: half up gives 28.13, rounding to even would give 28.12
    public void LateFee(string item, int daysLate, string expected)
    {
        Assert.Equal(decimal.Parse(expected, CultureInfo.InvariantCulture), Pricing.LateFee(item, daysLate));
    }

    [Fact]
    public void NegativeDaysAreRejected()
    {
        var ex = Assert.Throws<PricingException>(() => Pricing.LateFee("tent", -1));
        Assert.Equal("INVALID_DAYS", ex.Code);
    }

    [Fact]
    public void UnknownItemIsRejected()
    {
        var ex = Assert.Throws<PricingException>(() => Pricing.LateFee("canoe", 1));
        Assert.Equal("UNKNOWN_ITEM", ex.Code);
    }

    [Fact]
    public void ThereIsNoUpperLimitOnLateDays()
    {
        // Finding, not a bug fix: GetQuote limits a rental to 30 days, LateFee has no limit.
        Assert.Equal(1215.00m, Pricing.LateFee("tent", 45));
    }
}
