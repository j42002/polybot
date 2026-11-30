"""Fee registry: one place that says which fee applies where, with its source and date.

Rules
- Historical records are never edited. A changed fee is a NEW record with a new effective date.
- Judged experiments keep the coefficient they were frozen with (see FROZEN in this file and
  lab/fees/FROZEN_FEES.json). New research reads per-market data first, this registry second.
- Formula for both Polymarket venues: fee per share = coefficient x P x (1 - P).
  Kalshi taker: round-up to the cent of 0.07 x contracts x P x (1 - P).

  python lab/fees/fee_registry.py snapshot   rebuild data/fees/current_snapshot.json from logged Mirror reads
  python lab/fees/fee_registry.py selftest
"""
import csv
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MIRROR = os.path.join(ROOT, "data", "mirror15", "quotes.csv")
SNAPSHOT = os.path.join(ROOT, "data", "fees", "current_snapshot.json")

# Every record: venue, category, market, side, formula, coefficient, effective, source, retrieved, confidence, era.
RECORDS = [
    {"id": "pmus-btc5m-0095", "venue": "polymarket_us", "category": "crypto", "market": "btc-updown-5m",
     "side": "taker", "formula": "coef*P*(1-P) per share", "coefficient": 0.095, "effective": "<=2026-11-24",
     "source": "live market feeCoefficient read by agent.py (comment agent.py:78)", "retrieved": "2026-11-24",
     "confidence": "observed", "era": "historical"},
    {"id": "pmus-btc5m-011", "venue": "polymarket_us", "category": "crypto", "market": "btc-updown-5m",
     "side": "taker", "formula": "coef*P*(1-P) per share", "coefficient": 0.11, "effective": ">=2026-11-28T03:27Z (first read)",
     "source": "data/mirror15/quotes.csv pm5_fee (live gateway event feeCoefficient)", "retrieved": "2026-11-28..",
     "confidence": "observed", "era": "current"},
    {"id": "pmus-btc15m-011", "venue": "polymarket_us", "category": "crypto", "market": "btc-updown-15m",
     "side": "taker", "formula": "coef*P*(1-P) per share", "coefficient": 0.11, "effective": ">=2026-11-28T01:27Z (first read)",
     "source": "data/mirror15/quotes.csv pm_fee", "retrieved": "2026-11-28..", "confidence": "observed", "era": "current"},
    {"id": "pm-intl-crypto-007", "venue": "polymarket_intl", "category": "crypto", "market": "*", "side": "taker",
     "formula": "shares*coef*P*(1-P)", "coefficient": 0.07, "effective": "published (research 2026-11-29)",
     "source": "Polymarket docs, category default; check feesEnabled per market", "retrieved": "2026-11-29",
     "confidence": "published", "era": "reference",
     "note": "International venue restricts US residents. Reference only, never used for scoring here."},
    {"id": "pm-intl-sports-005", "venue": "polymarket_intl", "category": "sports", "market": "*", "side": "taker",
     "formula": "shares*coef*P*(1-P)", "coefficient": 0.05, "effective": "published (research 2026-11-29)",
     "source": "Polymarket docs, category default", "retrieved": "2026-11-29", "confidence": "published", "era": "reference"},
    {"id": "kalshi-taker-007", "venue": "kalshi", "category": "crypto", "market": "KXBTC15M", "side": "taker",
     "formula": "ceil_cent(0.07*C*P*(1-P))", "coefficient": 0.07, "effective": "2026-11 (Phase 1, maker15)",
     "source": "Kalshi fee schedule; backtest15.py:184", "retrieved": "2026-11-25", "confidence": "published", "era": "historical"},
    {"id": "kalshi-maker-00175", "venue": "kalshi", "category": "crypto", "market": "listed series only", "side": "maker",
     "formula": "ceil_cent(0.0175*C*P*(1-P))", "coefficient": 0.0175, "effective": "2026-11",
     "source": "Kalshi fee schedule; KXBTC15M reads 'quadratic' (no maker fee) on every graded row", "retrieved": "2026-11-26",
     "confidence": "published", "era": "historical"},
]

# Coefficients the judged experiments are frozen with. Changing one requires a new experiment version
# and a migration note in FROZEN_FEES.json (enforced by tests/test_fees.py).
FROZEN = {"5m paper tickets v18+": "pmus-btc5m-0095", "maker15": "kalshi-maker-00175 (stress) / none (graded)",
          "15m Phase 1": "kalshi-taker-007"}


def fee_per_share(price, coef):
    return coef * price * (1 - price)


def pnl_10(price, won, coef, friction=0.0):
    """$10 paper bet at `price` (+ friction added to the entry price), after a coef*P*(1-P) fee.
    Same arithmetic as agent.pnl_10 when friction is 0."""
    p = min(price + friction, 0.99)
    shares = 10 / p
    fee = fee_per_share(p, coef) * shares
    return round(shares * (1 - p) - fee, 2) if won else round(-(10 + fee), 2)


def record(rid):
    return next(r for r in RECORDS if r["id"] == rid)


def observed(rows, key):
    vals = [float(r[key]) for r in rows if r.get(key) not in (None, "")]
    c = Counter(vals)
    return {"reads": len(vals), "missing": len(rows) - len(vals), "values": {str(k): v for k, v in sorted(c.items())},
            "first_utc": next((r.get("logged_utc") for r in rows if r.get(key)), None),
            "last_utc": next((r.get("logged_utc") for r in reversed(rows) if r.get(key)), None)}


def build_snapshot(rows, now=None):
    return {"generated_utc": now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "data/mirror15/quotes.csv (read-only Mirror job, live gateway feeCoefficient)",
            "polymarket_us_btc5m": observed(rows, "pm5_fee"),
            "polymarket_us_btc15m": observed(rows, "pm_fee"),
            "judged_5m_coefficient": record(FROZEN["5m paper tickets v18+"])["coefficient"],
            "note": "Observed values describe the live market. Judged experiments keep their frozen coefficient; "
                    "alternate fees are reported only as labelled sensitivity lines (lab/fees/fee_sensitivity.py)."}


def load_rows(path=MIRROR):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def selftest():
    assert abs(fee_per_share(0.6, 0.11) - 0.0264) < 1e-9
    assert pnl_10(0.6, True, 0.095) == round(10 / 0.6 * 0.4 - 0.095 * 0.6 * 0.4 * 10 / 0.6, 2)
    assert pnl_10(0.6, False, 0.0) == -10.0 and pnl_10(0.6, True, 0.0, friction=0.01) < pnl_10(0.6, True, 0.0)
    rows = [{"pm5_fee": "0.11", "pm_fee": "", "logged_utc": "a"}, {"pm5_fee": "0.11", "pm_fee": "0.11", "logged_utc": "b"}]
    s = build_snapshot(rows, now="t")
    assert s["polymarket_us_btc5m"] == {"reads": 2, "missing": 0, "values": {"0.11": 2}, "first_utc": "a", "last_utc": "b"}
    assert s["polymarket_us_btc15m"]["missing"] == 1 and s["judged_5m_coefficient"] == 0.095
    assert len({r["id"] for r in RECORDS}) == len(RECORDS)
    for r in RECORDS:
        assert {"venue", "category", "market", "side", "coefficient", "effective", "source", "retrieved", "confidence", "era"} <= set(r)
    print("FEE REGISTRY SELFTEST OK")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "snapshot"
    if cmd == "selftest":
        selftest()
    else:
        os.makedirs(os.path.dirname(SNAPSHOT), exist_ok=True)
        snap = build_snapshot(load_rows())
        json.dump(snap, open(SNAPSHOT, "w", encoding="utf-8"), indent=1)
        print(json.dumps(snap, indent=1))
