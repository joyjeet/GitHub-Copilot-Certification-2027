// LEGACY CLASS, KEPT ON PURPOSE.
// Chapter 13 uses this file for the C# refactoring and modernization lab. It works, and
// LegacyInvoiceTests pins its current behaviour, but it is written in an old style: non-generic
// collections, string concatenation in a loop, a catch-all handler, public fields and a flag argument.
// Do not "fix" it outside the lab.
#pragma warning disable CS8600, CS8602, CS8604
using System.Collections;

namespace Trailhead.Rentals;

public class LegacyInvoice
{
    public ArrayList Lines = new ArrayList();
    public string Customer = "";

    public void Add(string item, int days, object total)
    {
        Hashtable h = new Hashtable();
        h["item"] = item;
        h["days"] = days;
        h["total"] = total;
        Lines.Add(h);
    }

    public string Print(bool csv)
    {
        string s = "";
        double sum = 0;
        if (csv == false)
        {
            s = s + "INVOICE FOR " + Customer.ToUpper() + "\n";
        }
        for (int i = 0; i < Lines.Count; i++)
        {
            Hashtable h = (Hashtable)Lines[i];
            double t = 0;
            try
            {
                t = Convert.ToDouble(h["total"], System.Globalization.CultureInfo.InvariantCulture);
            }
            catch (Exception)
            {
                t = 0;
            }
            sum = sum + t;
            if (csv == true)
            {
                s = s + h["item"] + "," + h["days"] + "," + t.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture) + "\n";
            }
            else
            {
                s = s + h["item"].ToString().PadRight(10) + h["days"] + " days  $" + t.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture) + "\n";
            }
        }
        if (csv == false)
        {
            s = s + "TOTAL $" + sum.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture) + "\n";
        }
        return s;
    }
}
