#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason - entry for @arif-hen on make.fun.

One exact BTC USD price for next Friday (2026-12-18) and the sharpest reason
behind it, grounded in the week's actual tape: BTC spiked to ~50,433 on Dec 9
and was rejected same-day (-6.96% Dec 10), then spent five sessions pinned in
a tight 46,900-47,700 band. Writes $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib-only, no network.
"""
import os

LINE = (
    "Next Friday, Dec 18: BTC $47,850. Five sessions pinned under the Dec 9 "
    "rejection wick at 50,400, and with no macro catalyst before Friday, the "
    "grind toward the top of that range is the trade — the 50k sellers "
    "haven't gone anywhere."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
