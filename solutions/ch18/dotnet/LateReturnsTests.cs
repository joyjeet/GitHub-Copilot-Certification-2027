using System.Globalization;
using System.Text.Json;
using Trailhead.Rentals;
using Xunit;

namespace Trailhead.Solutions.Ch18;

/// <summary>The C# implementation must agree with capstone/late_return_cases.json, as the Python one does.</summary>
public class LateReturnsContractTests
{
    private static readonly JsonElement Contract =
        JsonDocument.Parse(File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "late_return_cases.json"))).RootElement;

    public static IEnumerable<object[]> Cases() =>
        Contract.GetProperty("cases").EnumerateArray().Select(c => new object[] { c.GetProperty("name").GetString()!, c.GetRawText() });

    public static IEnumerable<object[]> Errors() =>
        Contract.GetProperty("errors").EnumerateArray().Select(c => new object[] { c.GetProperty("name").GetString()!, c.GetRawText() });

    private static decimal Dec(JsonElement c, string name) => decimal.Parse(c.GetProperty(name).GetString()!, CultureInfo.InvariantCulture);

    private static DateOnly Day(JsonElement c, string name) => DateOnly.Parse(c.GetProperty(name).GetString()!, CultureInfo.InvariantCulture);

    private static LateReturn Run(JsonElement c) => LateReturns.Settle(
        c.GetProperty("item").GetString()!, Day(c, "start"), Day(c, "due"), Day(c, "returned"), c.GetProperty("member").GetBoolean());

    [Theory]
    [MemberData(nameof(Cases))]
    public void Case(string name, string json)
    {
        var c = JsonDocument.Parse(json).RootElement;
        var r = Run(c);
        Assert.True(c.GetProperty("days_late").GetInt32() == r.DaysLate, name);
        Assert.Equal(c.GetProperty("chargeable_days").GetInt32(), r.ChargeableDays);
        Assert.Equal(Dec(c, "fee"), r.Fee);
        Assert.Equal(c.GetProperty("capped").GetBoolean(), r.Capped);
        Assert.Equal(Dec(c, "rental_total"), r.RentalTotal);
        Assert.Equal(Dec(c, "total_due"), r.TotalDue);
    }

    [Theory]
    [MemberData(nameof(Errors))]
    public void Error(string name, string json)
    {
        var c = JsonDocument.Parse(json).RootElement;
        var ex = Assert.Throws<PricingException>(() => Run(c));
        Assert.True(c.GetProperty("code").GetString() == ex.Code, name);
    }

    [Fact]
    public void RulesInTheContractMatchTheConstants()
    {
        var rules = Contract.GetProperty("rules");
        Assert.Equal(LateReturns.LateFeeCapDailyRates, rules.GetProperty("late_fee_cap_daily_rates").GetInt32());
        Assert.Equal(LateReturns.MemberGraceDays, rules.GetProperty("member_grace_days").GetInt32());
        Assert.Equal(Pricing.LateFeeMultiplier, Dec(rules, "late_fee_multiplier"));
    }
}
