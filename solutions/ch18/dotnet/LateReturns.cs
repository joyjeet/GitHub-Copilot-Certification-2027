using Trailhead.Rentals;

namespace Trailhead.Solutions.Ch18;

/// <summary>What the customer owes when an item comes back.</summary>
public sealed record LateReturn(
    string Item,
    int DaysLate,
    int ChargeableDays,
    decimal Fee,
    bool Capped,
    decimal RentalTotal,
    decimal TotalDue);

/// <summary>
/// Late-return settlement for Trailhead Gear Rentals (fictional company, synthetic data).
/// Capstone reference solution, written by hand for the course. The same rules are implemented in Python
/// (solutions/ch18/late_returns.py); both are checked against capstone/late_return_cases.json.
/// </summary>
public static class LateReturns
{
    /// <summary>A late fee is never more than this number of daily rates of the item.</summary>
    public const int LateFeeCapDailyRates = 10;

    /// <summary>A member's first late day is not charged.</summary>
    public const int MemberGraceDays = 1;

    /// <summary>Settle a rental on return: the rental total plus a capped late fee. Discounts never reduce the fee.</summary>
    public static LateReturn Settle(string item, DateOnly start, DateOnly due, DateOnly returned, bool member = false)
    {
        var rental = Pricing.GetQuote(item, start, due, member);   // UNKNOWN_ITEM first, then INVALID_DATES or TOO_LONG
        if (returned < start)
        {
            throw new PricingException("INVALID_DATES", "An item cannot be returned before the rental starts.");
        }
        var daysLate = Math.Max(0, returned.DayNumber - due.DayNumber);
        var chargeableDays = Math.Max(0, daysLate - (member ? MemberGraceDays : 0));
        var uncapped = Pricing.LateFee(item, chargeableDays);       // rounds once, after multiplying by the number of days
        var cap = Math.Round(Pricing.DailyRates[item] * LateFeeCapDailyRates, 2, MidpointRounding.AwayFromZero);
        var fee = Math.Min(uncapped, cap);
        return new LateReturn(item, daysLate, chargeableDays, fee, uncapped > cap, rental.Total, rental.Total + fee);
    }
}
