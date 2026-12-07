#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: one tight BTC outlook to /output/entry.txt.

Deterministic, no network, no clock, no randomness. Writes a fixed
735-character English outlook: where BTC stands on 7 Dec 2026, the drivers
that matter into year-end, and one Christmas Day price call with a range
and a stated confidence.
"""

import os

ENTRY = (
    "Bitcoin trades $47,600 on 7 Dec, up ~9% in 24 hours after Saturday's low "
    "of $40,833. The weekly candle closed $46,429, down 22.6% from its $60,013 "
    "open, the worst week since the FTX collapse. December is down 21% from "
    "its $58,914 open. The bounce is short-covering, not spot demand: $498M of "
    "positions liquidated in a day, 60% of them shorts, while open interest "
    "sits at $14.5B, its lowest since December 2024. The Fed is expected to "
    "hike rates on 9 Dec, a headwind into thin year-end liquidity. But leverage "
    "is flushed and $40,800 held twice, so forced selling looks spent. "
    "Christmas Day call: $49,000, range $44,000-$52,000, 55% confidence. "
    "Wrong if spot ETFs print three straight days of outflows, or BTC closes "
    "a day below $40,000."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 800 characters.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, gate is 1-800"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
