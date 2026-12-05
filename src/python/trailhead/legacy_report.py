# LEGACY MODULE, KEPT ON PURPOSE.
# Chapter 13 uses this file for the refactoring and modernization labs. It works, and
# tests/test_legacy_report.py pins its current behaviour, but it is written in an old style:
# a mutable default argument, a bare except, manual file handling, %-formatting, one long
# function and a flag argument. Do not "fix" it outside the lab.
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
