using System.Globalization;
using Trailhead.Rentals;
using Xunit;

namespace Trailhead.Solutions.Ch13;

/// <summary>ModernInvoice must print what LegacyInvoice prints for the pinned cases.</summary>
public class ModernInvoiceTests
{
    private static (LegacyInvoice Legacy, ModernInvoice Modern) Build(string customer, params (string Item, int Days, string? Total)[] lines)
    {
        var legacy = new LegacyInvoice { Customer = customer };
        var modern = new ModernInvoice(customer);
        foreach (var (item, days, total) in lines)
        {
            legacy.Add(item, days, total!);
            modern.Add(item, days, total);
        }
        return (legacy, modern);
    }

    [Fact]
    public void PinnedCasePrintsTheSameTextAndCsvAsLegacy()
    {
        var (legacy, modern) = Build("Avery", ("tent", 2, "36.00"), ("stove", 3, "oops"));

        // The literal strings are the ones LegacyInvoiceTests pins in src/dotnet.
        Assert.Equal("INVOICE FOR AVERY\ntent      2 days  $36.00\nstove     3 days  $0.00\nTOTAL $36.00\n", modern.PrintText());
        Assert.Equal("tent,2,36.00\nstove,3,0.00\n", modern.PrintCsv());
        Assert.Equal(legacy.Print(false), modern.PrintText());
        Assert.Equal(legacy.Print(true), modern.PrintCsv());
    }

    [Theory]
    [InlineData("36.00")]
    [InlineData("42.5")]
    [InlineData("1,275.00")]
    [InlineData(" 9 ")]
    [InlineData("-3.10")]
    [InlineData("1e2")]
    [InlineData("oops")]
    [InlineData("")]
    [InlineData(null)]
    public void TextTotalsAreReadLikeLegacy(string? total)
    {
        var (legacy, modern) = Build("Blake", ("kayak", 1, total), ("backpack", 12, "108.00"));

        Assert.Equal(legacy.Print(false), modern.PrintText());
        Assert.Equal(legacy.Print(true), modern.PrintCsv());
    }

    [Fact]
    public void EmptyInvoiceMatchesLegacy()
    {
        var (legacy, modern) = Build("Casey O'Neil");

        Assert.Equal("INVOICE FOR CASEY O'NEIL\nTOTAL $0.00\n", modern.PrintText());
        Assert.Equal(legacy.Print(false), modern.PrintText());
        Assert.Equal(string.Empty, modern.PrintCsv());
        Assert.Equal(legacy.Print(true), modern.PrintCsv());
    }

    [Fact]
    public void LongItemNamesAreNotTruncated()
    {
        var (legacy, modern) = Build("Avery", ("kayak-double", 30, "1275.00"));

        Assert.Equal("INVOICE FOR AVERY\nkayak-double30 days  $1275.00\nTOTAL $1275.00\n", modern.PrintText());
        Assert.Equal(legacy.Print(false), modern.PrintText());
    }

    [Fact]
    public void OutputDoesNotDependOnTheCurrentCulture()
    {
        var previous = CultureInfo.CurrentCulture;
        try
        {
            CultureInfo.CurrentCulture = new CultureInfo("de-DE");   // decimal comma, dot as group separator
            var (legacy, modern) = Build("Avery", ("tent", 2, "36.50"));
            Assert.Equal("tent,2,36.50\n", modern.PrintCsv());
            Assert.Equal(legacy.Print(true), modern.PrintCsv());
        }
        finally
        {
            CultureInfo.CurrentCulture = previous;
        }
    }

    [Fact]
    public void LinesAreTypedRecordsWithValueEquality()
    {
        var invoice = new ModernInvoice("Avery");
        invoice.Add("tent", 2, 36.00m);
        invoice.Add("stove", 3, "oops");

        Assert.Equal(new InvoiceLine("tent", 2, 36.00m), invoice.Lines[0]);
        Assert.Equal(new InvoiceLine("stove", 3, 0m), invoice.Lines[1]);
        Assert.Equal(36.00m, invoice.Total);
    }

    [Fact]
    public void DecimalTotalsAreExact()
    {
        // Ten lines of 0.10 are exactly 1.00 as decimals. The same sum as doubles is 0.9999999999999999.
        var invoice = new ModernInvoice("Avery");
        var asDouble = 0.0;
        for (var i = 0; i < 10; i++)
        {
            invoice.Add("stove", 1, "0.10");
            asDouble += 0.10;
        }

        Assert.Equal(1.00m, invoice.Total);
        Assert.NotEqual(1.0, asDouble);
    }

    [Fact]
    public void KnownDifferenceNotANumberCountsAsZero()
    {
        // Documented difference outside the pinned cases: "NaN" parses as a double, not as a decimal.
        var (legacy, modern) = Build("Avery", ("stove", 1, "NaN"));

        Assert.Equal("stove,1,NaN\n", legacy.Print(true));
        Assert.Equal("stove,1,0.00\n", modern.PrintCsv());
    }

    [Fact]
    public void NullCustomerIsRejected()
    {
        Assert.Throws<ArgumentNullException>(() => new ModernInvoice(null!));
    }
}
