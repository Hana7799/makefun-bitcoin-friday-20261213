"""Write the one-line Bitcoin Friday call to /output/entry.txt.

Forecast basis (fresh data 2026-12-15): BTC crashed about 6.9% today
to roughly $44,237 (Binance, 06:22 UTC), losing the $46,000 support
level, with hundreds of millions of dollars of leveraged longs
liquidated and Fear & Greed at 5 (extreme fear). About $1.5B of
Bitcoin options expire Friday 18 Dec 2026 at 08:00 UTC; max pain is
$51,000, far above spot, so no pin pulls price up, while dealers who
sold puts near the $45,000 strike hedge by selling into weakness.
The Bank of Japan is also expected to hike to 1.50% that Friday.
So the call is $43,460, roughly 1.8% below today's spot, inside
recent daily volatility: one exact dated number, one concrete
mechanism, no range, no hedge.

v3 iteration (standing v2 ranked 1295/6100): v2's $46,540 BoJ
carry-unwind call now needs a 5% rebound in three days after today's
crash, and board neighbours crowd the $46.2-46.4k expiry-pin lane.
v3 marks the number to 15 Dec spot and switches to the mechanical
dealer-hedging flow that the lost $45,000 strike sets off into
Friday's expiry.
"""

import os

LINE = (
    "BTC $43,460 on Friday 18 Dec: dealers short $45,000 puts must "
    "sell more Bitcoin as price falls, dragging it lower into "
    "Friday's options expiry."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
