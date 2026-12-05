using System.Globalization;
using System.Text.Json;
using Trailhead.Rentals;
using Xunit;

namespace Trailhead.Rentals.Tests;

/// <summary>Starting tests. Coverage is incomplete on purpose (see Chapter 14); the contract tests below are complete.</summary>
public class PricingTests
{
    [Fact]
    public void OneDayTent()
    {
        var q = Pricing.GetQuote("tent", new DateOnly(2027, 3, 1), new DateOnly(2027, 3, 2));
        Assert.Equal(new Quote("tent", 1, 18.00m, 0.00m, 18.00m), q);
    }

    [Fact]
    public void UnknownItemIsRejected()
    {
        var ex = Assert.Throws<PricingException>(() => Pricing.GetQuote("canoe", new DateOnly(2027, 3, 1), new DateOnly(2027, 3, 2)));
        Assert.Equal("UNKNOWN_ITEM", ex.Code);
    }
}

/// <summary>Both language implementations must agree with contract/pricing_cases.json.</summary>
public class ContractTests
{
    private static readonly JsonElement Contract =
        JsonDocument.Parse(File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "pricing_cases.json"))).RootElement;

    public static IEnumerable<object[]> Cases() =>
        Contract.GetProperty("cases").EnumerateArray().Select(c => new object[] { c.GetProperty("name").GetString()!, c.GetRawText() });

    public static IEnumerable<object[]> Errors() =>
        Contract.GetProperty("errors").EnumerateArray().Select(c => new object[] { c.GetProperty("name").GetString()!, c.GetRawText() });

    private static decimal Dec(JsonElement c, string name) => decimal.Parse(c.GetProperty(name).GetString()!, CultureInfo.InvariantCulture);

    private static Quote Run(JsonElement c) => Pricing.GetQuote(
        c.GetProperty("item").GetString()!,
        DateOnly.Parse(c.GetProperty("start").GetString()!, CultureInfo.InvariantCulture),
        DateOnly.Parse(c.GetProperty("end").GetString()!, CultureInfo.InvariantCulture),
        c.GetProperty("member").GetBoolean());

    [Theory]
    [MemberData(nameof(Cases))]
    public void Case(string name, string json)
    {
        var c = JsonDocument.Parse(json).RootElement;
        var q = Run(c);
        Assert.True(c.GetProperty("days").GetInt32() == q.Days, name);
        Assert.Equal(Dec(c, "subtotal"), q.Subtotal);
        Assert.Equal(Dec(c, "discount"), q.Discount);
        Assert.Equal(Dec(c, "total"), q.Total);
    }

    [Theory]
    [MemberData(nameof(Errors))]
    public void Error(string name, string json)
    {
        var c = JsonDocument.Parse(json).RootElement;
        var ex = Assert.Throws<PricingException>(() => Run(c));
        Assert.True(c.GetProperty("code").GetString() == ex.Code, name);
    }
}

public class LegacyInvoiceTests
{
    [Fact]
    public void PrintsTextAndCsvAsToday()
    {
        var inv = new LegacyInvoice { Customer = "Avery" };
        inv.Add("tent", 2, "36.00");
        inv.Add("stove", 3, "oops");
        Assert.Equal("INVOICE FOR AVERY\ntent      2 days  $36.00\nstove     3 days  $0.00\nTOTAL $36.00\n", inv.Print(false));
        Assert.Equal("tent,2,36.00\nstove,3,0.00\n", inv.Print(true));
    }
}
