using System.Globalization;
using System.Text;

namespace Trailhead.Solutions.Ch13;

/// <summary>One invoice line. A record gives value equality, a readable ToString and immutability.</summary>
/// <param name="Item">Item name, for example "tent".</param>
/// <param name="Days">Charged days.</param>
/// <param name="Total">Line total. <see cref="decimal"/>, because money must not use binary floating point.</param>
public sealed record InvoiceLine(string Item, int Days, decimal Total);

/// <summary>
/// Chapter 13 reference modernization of <c>Trailhead.Rentals.LegacyInvoice</c>.
/// It prints the same text as the legacy class for the pinned cases (see ModernInvoiceTests).
/// </summary>
/// <remarks>
/// What changed, one step at a time:
/// <list type="bullet">
/// <item><c>ArrayList</c> of <c>Hashtable</c> became <c>List&lt;InvoiceLine&gt;</c>: no casts, no string keys.</item>
/// <item>Public mutable fields became a constructor parameter and a read-only view of the lines.</item>
/// <item><c>double</c> became <c>decimal</c>.</item>
/// <item>String concatenation in a loop became one <c>StringBuilder</c>.</item>
/// <item>The catch-all handler became <c>decimal.TryParse</c>: no exception is used for control flow.</item>
/// <item>The flag argument <c>Print(bool csv)</c> became two methods with clear names.</item>
/// </list>
/// Behaviour kept on purpose: a total that cannot be read counts as 0, lines end with "\n" on every
/// platform, numbers use the invariant culture, and the item column is padded to 10 characters.
/// Known difference outside the pinned cases: "NaN" and "Infinity" are valid text for a double but
/// not for a decimal, so the legacy class prints them and this class counts them as 0.
/// </remarks>
public sealed class ModernInvoice(string customer)
{
    private const NumberStyles TotalStyles = NumberStyles.Float | NumberStyles.AllowThousands;
    private readonly List<InvoiceLine> _lines = [];

    public string Customer { get; } = customer ?? throw new ArgumentNullException(nameof(customer));

    public IReadOnlyList<InvoiceLine> Lines => _lines;

    public decimal Total => _lines.Sum(line => line.Total);

    /// <summary>Add a line whose total is already a number.</summary>
    public void Add(string item, int days, decimal total)
    {
        ArgumentNullException.ThrowIfNull(item);
        _lines.Add(new InvoiceLine(item, days, total));
    }

    /// <summary>
    /// Add a line whose total arrives as text, as it did in the legacy class.
    /// Text that is not a number counts as 0, which is what the legacy catch-all handler did.
    /// </summary>
    public void Add(string item, int days, string? total) => Add(item, days, ParseTotal(total));

    /// <summary>Read a total written with the invariant culture; return 0 when it is missing or not a number.</summary>
    public static decimal ParseTotal(string? text) =>
        decimal.TryParse(text, TotalStyles, CultureInfo.InvariantCulture, out var value) ? value : 0m;

    /// <summary>The fixed-width invoice: a heading, one line per item and the total.</summary>
    public string PrintText()
    {
        var text = new StringBuilder();
        text.Append("INVOICE FOR ").Append(Customer.ToUpperInvariant()).Append('\n');
        foreach (var line in _lines)
        {
            text.Append(line.Item.PadRight(10)).Append(line.Days).Append(" days  $").Append(Money(line.Total)).Append('\n');
        }
        text.Append("TOTAL $").Append(Money(Total)).Append('\n');
        return text.ToString();
    }

    /// <summary>One "item,days,total" line per item, without a header, as the legacy class printed it.</summary>
    public string PrintCsv()
    {
        var text = new StringBuilder();
        foreach (var line in _lines)
        {
            text.Append(line.Item).Append(',').Append(line.Days).Append(',').Append(Money(line.Total)).Append('\n');
        }
        return text.ToString();
    }

    private static string Money(decimal value) => value.ToString("0.00", CultureInfo.InvariantCulture);
}
