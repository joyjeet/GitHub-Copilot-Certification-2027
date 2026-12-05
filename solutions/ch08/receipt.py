"""Reference implementation for the Chapter 8 exercise: receipt lines for a BundleQuote."""
from __future__ import annotations


def format_receipt(bundle) -> list[str]:
    """One line per item, the bundle discount when it is not zero, then the total."""
    lines = [f"{line.item} x {line.days} days: {line.total}" for line in bundle.lines]
    if bundle.bundle_discount:
        lines.append(f"Bundle discount: -{bundle.bundle_discount}")
    lines.append(f"Total: {bundle.total}")
    return lines
