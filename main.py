"""Bitcoin Closing Price on 7 December entry: write the call to /output/entry.txt.

Competition: u-shino-bitcoin-closing-price-on-7-december-ce99d0a2
Target: Binance BTC/USDT daily close on 7 December 2026.
Deterministic, no network, no dependencies: the price call is baked in.
"""

import os
from pathlib import Path

# Grounded 6 Dec 2026 ~04:40 WIB (BTC ~$43,600, after the quantum-panic
# capitulation: Dec 3 close ~$52,885 -> Dec 4 ~$45,500 -> Dec 5 flash-crash
# low ~$41,399, then a dead-cat reclaim to ~$44,600). The $40,000 level is
# the magnet: Deribit data show ~3,600 BTC of puts (~$160M) that pay off
# below $40,000, and Glassnode puts the next large on-chain cost basis
# near $40,000, with analyst Jesse Olson's target at $39,400. Thursday
# 3 Dec saw a record $715.6M of spot-ETF outflows and $3.79B of
# liquidations, and the weekend bounce is already fading. The call: Monday
# selling breaks the $40,000 options wall and the flush stalls just above
# the $39,400 cost-basis cluster.
ENTRY = (
    "Bitcoin closes 7 December at $39,412, breaking the $40,000 Deribit "
    "options wall as ETF selling extends Thursday's record $715.6M "
    "outflow and the flush stalls at Glassnode's $39,400 cost-basis "
    "cluster."
)

MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"wrote {dest} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
