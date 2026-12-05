"""Chapter 13 exercise starter. This is a copy of trailhead/legacy_report.py: it works, and it is old-style.

Your task (see README.md in this folder): modernize it in small steps, with Copilot's help, and keep
test_my_report.py as the safety net. Run the tests after every step.
"""
import os


def make_report(rentals, fmt='txt', out=None, totals={}):
    lines = []
    if fmt == 'txt':
        lines.append('TRAILHEAD GEAR RENTALS - REPORT')
        lines.append('=' * 31)
    elif fmt == 'csv':
        lines.append('customer,item,days,total')
    else:
        return None
    i = 0
    while i < len(rentals):
        r = rentals[i]
        try:
            t = float(r['total'])
        except:
            t = 0.0
        if r['customer'] in totals:
            totals[r['customer']] = totals[r['customer']] + t
        else:
            totals[r['customer']] = t
        if fmt == 'txt':
            lines.append('%-12s %-10s %2d days  $%8.2f' % (r['customer'], r['item'], r['days'], t))
        else:
            lines.append(r['customer'] + ',' + r['item'] + ',' + str(r['days']) + ',' + ('%.2f' % t))
        i = i + 1
    if fmt == 'txt':
        lines.append('-' * 31)
        for c in sorted(totals.keys()):
            lines.append('%-12s total $%8.2f' % (c, totals[c]))
    text = '\n'.join(lines) + '\n'
    if out != None:
        d = os.path.dirname(out)
        if d != '' and not os.path.exists(d):
            os.makedirs(d)
        f = open(out, 'w')
        f.write(text)
        f.close()
    return text
