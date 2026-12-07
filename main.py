#!/usr/bin/env python3
"""Christmas Day Bitcoin Call v2.

Writes the forecast text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Plain standard library only:
no network, no secrets, no dependencies.
"""

import os

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, 18% above its $40,800 low "
    "two days ago \u2014 the sharpest snapback of the crash. The sell-off was "
    "a crowded unwind, not a verdict on Bitcoin: November saw record $6.2 "
    "billion of ETF outflows, $1.8 billion last week, and Glassnode estimates "
    "40% was hedge funds closing basis trades. The trigger, fear that AI "
    "could break encryption, is already fading as AI firms dismiss it, and "
    "the $498 million of liquidations in a day \u2014 60% shorts \u2014 shows "
    "how one-sided positioning had become. The 9 December Fed hike to "
    "4.00\u20134.25% is 96% priced, so the risk is the dot plot, not the "
    "decision. Call: $55,000 on Christmas Day, range $48,000\u2013$61,000, 50% "
    "confidence. Wrong if ETF outflows resume at November's pace or the Fed "
    "signals a 2027 tightening cycle."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
