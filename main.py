"""Your Wallet's One-Line Yelp Review of Your Spending.

Drafts considered:
1. "One star: he keeps emptying me and blaming the economy." (too generic)
2. A version about receipts and coins in the couch (no subscription sting)
3. A 2 a.m. impulse subscription plus a forgotten gym app, ending with
   the wallet denying it is a financial plan.
Revision: led with the 2:14 a.m. timestamp for immediacy, swapped "calls me
the problem" for the more wallet-specific image of him patting the empty
card slots as if the wallet hid the money, and tightened the closer.
"""

import os
from pathlib import Path

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 At 2:14 a.m. he bought an $89 'emergency' ramen "
    "subscription, renews a gym app unopened since March, then pats my empty "
    "slots like I hid the money. Sir, I'm leather, not a financial plan."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
