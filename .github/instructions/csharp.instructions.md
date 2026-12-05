---
applyTo: "**/*.cs"
---
# C# conventions for Trailhead Gear Rentals

- Target .NET 10 with nullable reference types enabled. Use file-scoped namespaces.
- Use `decimal` with the `m` suffix for money, for example `18.00m`. Never use `double` or `float` for money.
- Round with `Math.Round(value, 2, MidpointRounding.AwayFromZero)`, as `Money` does in `Pricing.cs`.
- Report a broken pricing rule by throwing `PricingException(code, message)`. Do not throw a bare `ArgumentException`.
- Add an XML `<summary>` comment to every public type and member.
- Prefer records for immutable data and `DateOnly` for dates without a time.
- Write tests with xUnit: `[Fact]` for one case and `[Theory]` for a table of cases.
- Check an error by its code: `Assert.Throws<PricingException>(...)`, then assert the `Code` property.
- After a change, run `dotnet test` from `src/dotnet`.
