namespace Trailhead.Rentals;

/// <summary>A pricing rule was violated. <see cref="Code"/> is stable; the message is for people.</summary>
public sealed class PricingException(string code, string message) : Exception(message)
{
    public string Code { get; } = code;
}

public sealed record Quote(string Item, int Days, decimal Subtotal, decimal Discount, decimal Total);

/// <summary>
/// Rental pricing rules for Trailhead Gear Rentals (fictional company, synthetic data).
/// The same rules are implemented in Python (src/python/trailhead/pricing.py); both are checked against
/// contract/pricing_cases.json.
/// </summary>
public static class Pricing
{
    public const decimal WeeklyDiscount = 0.15m;   // rentals of 7 days or more
    public const decimal MemberDiscount = 0.10m;   // members, any length
    public const int MaxRentalDays = 30;
    public const decimal LateFeeMultiplier = 1.5m;

    public static readonly IReadOnlyDictionary<string, decimal> DailyRates = new Dictionary<string, decimal>
    {
        ["tent"] = 18.00m,
        ["kayak"] = 42.50m,
        ["stove"] = 6.25m,
        ["backpack"] = 9.00m,
    };

    private static decimal Money(decimal value) => Math.Round(value, 2, MidpointRounding.AwayFromZero);

    /// <summary>Number of charged days. The end date is the return date and is not charged.</summary>
    public static int RentalDays(DateOnly start, DateOnly end)
    {
        var days = end.DayNumber - start.DayNumber;
        if (days < 1)
        {
            throw new PricingException("INVALID_DATES", "The return date must be after the start date.");
        }
        if (days > MaxRentalDays)
        {
            throw new PricingException("TOO_LONG", $"Rentals are limited to {MaxRentalDays} days.");
        }
        return days;
    }

    /// <summary>Price a rental. Discounts do not stack: the larger of the weekly and member discount applies.</summary>
    public static Quote GetQuote(string item, DateOnly start, DateOnly end, bool member = false)
    {
        if (!DailyRates.TryGetValue(item, out var rate))
        {
            throw new PricingException("UNKNOWN_ITEM", $"Unknown item: '{item}'.");
        }
        var days = RentalDays(start, end);
        var subtotal = Money(rate * days);
        var discountRate = days >= 7 ? WeeklyDiscount : 0m;
        if (member)
        {
            discountRate = Math.Max(discountRate, MemberDiscount);
        }
        var discount = Money(subtotal * discountRate);
        return new Quote(item, days, subtotal, discount, subtotal - discount);
    }

    /// <summary>Fee for a late return: 1.5 times the daily rate for each late day.</summary>
    public static decimal LateFee(string item, int daysLate)
    {
        if (!DailyRates.TryGetValue(item, out var rate))
        {
            throw new PricingException("UNKNOWN_ITEM", $"Unknown item: '{item}'.");
        }
        if (daysLate < 0)
        {
            throw new PricingException("INVALID_DAYS", "daysLate cannot be negative.");
        }
        return Money(rate * LateFeeMultiplier * daysLate);
    }
}
