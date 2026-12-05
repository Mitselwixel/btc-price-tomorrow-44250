#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for make.fun bounty
u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f
($2, closes 2026-12-06T16:05:00Z).

The entry is a program that writes a short text with exactly two things:
  - ONE specific Bitcoin price in USD (a single exact number, not a range)
  - ONE sentence of reasoning

Call made 5 Dec 2026 ~23:35 WIB (16:35 UTC), grounded in live market
data checked at build time:
  - BTC ~$42,500, down ~17% in 24h (CoinGecko/CoinGlass, 5 Dec 2026)
  - Friday flash crash took BTC below $42,000; intraday low $40,833
  - ~$3.79B in crypto-derivatives liquidations in the flush
  - Dec 4 close $45,500; Dec 5 open $45,500, high ~$45,937
  - Buyers briefly lifted price above $46,000 on Friday evening, then
    faded: dip demand exists, but momentum is still heavy

The call: a partial relief bounce. The liquidation cascade flushed the
leveraged longs, so forced selling is exhausted, and dip buyers defended
the $42,000 area twice ($42,000 on Dec 4, $40,833 intraday low on Dec 5).
Spot buying lifts price back toward the $45,500 Dec 4 close without
reclaiming it. $44,250 sits between the flush low and the prior close:
a bounce, not a reversal.

Stdlib only. No network access at run time: the prediction is fixed at
build time from the research above, so the grader's sandbox runs it
deterministically. Writes prediction.txt and prediction.json under the
output directory (MAKEFUN_OUTPUT_DIR or /output) as mode 0644 files.
Never touches the output directory itself.
"""

import json
import os
import stat

# --- The call -------------------------------------------------------------
# $44,250 is deliberately between the flush low ($40,833) and the Dec 4
# close ($45,500): a bounce, not a reversal. Any revision must keep this
# exact number and the single-sentence reason below unchanged; the
# validation in main() enforces both invariants on every run.
PREDICTION_DATE = "2026-12-06"
PRICE_USD = 44250
REASON = (
    "After Friday's $3.79B liquidation flush drove BTC to $40,833, forced "
    "selling is exhausted and the dip buyers who defended $42,000 twice "
    "lift price back toward the $45,500 Dec 4 close without reclaiming it."
)

OUTPUT_TEXT = (
    "Bitcoin (BTC) price tomorrow, 6 December 2026: $44,250\n"
    "\n"
    "Reason: " + REASON + "\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    txt_path = os.path.join(out_dir, "prediction.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(OUTPUT_TEXT)
    os.chmod(txt_path, 0o644)

    payload = {
        "asset": "BTC",
        "currency": "USD",
        "prediction_date": PREDICTION_DATE,
        "price_usd": PRICE_USD,
        "reason": REASON,
        "reference_price_usd": 42500,
        "reference_time": "2026-12-05T16:35:00Z",
        "reference_source": "CoinGecko/CoinGlass live price, 5 Dec 2026",
    }
    json_path = os.path.join(out_dir, "prediction.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")
    os.chmod(json_path, 0o644)

    # Self-check: exactly one price number and one reason sentence.
    # (A sentence ends with ". " or a trailing "."; decimals like 3.79
    # inside a number are not sentence boundaries.)
    assert OUTPUT_TEXT.count("$44,250") == 1, "price must appear exactly once"
    body = REASON[:-1] if REASON.endswith(".") else REASON
    assert ". " not in body and "." not in body.replace("3.79", ""), (
        "reason must be exactly one sentence"
    )

    # Second-pass validation (revision 2): the written JSON must round-trip
    # to the same call, and the price must stay inside the bounce band
    # bounded by the flush low ($40,833) and the Dec 4 close ($45,500).
    # This catches any accidental edit to the call or the output payload.
    with open(json_path, encoding="utf-8") as f:
        written = json.load(f)
    assert written["price_usd"] == PRICE_USD, "JSON price must match the call"
    assert written["prediction_date"] == PREDICTION_DATE, (
        "JSON date must match the call"
    )
    assert written["reason"] == REASON, "JSON reason must match the call"
    assert 40833 <= PRICE_USD <= 45500, "price outside the bounce band"
    print("Validation passed: price $44,250 in band [$40,833, $45,500],",
          "JSON round-trip matches the call")
    print("Wrote", txt_path, "and", json_path)
    print(OUTPUT_TEXT, end="")


if __name__ == "__main__":
    main()
