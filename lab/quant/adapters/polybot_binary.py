"""Offline adapter: Polybot's own committed records -> typed rows for Polymarket US binary contracts.

Read-only. Reads only APPROVED_DATASETS via the sandbox allowlist. Never fetches, never writes.
Uses Polybot's official settlement (results.csv `winner`, from settlementPx), never a spot exchange.
Missing inputs raise DataUnavailable (fail closed): the experiment is then recorded as UNTESTED.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from security.sandbox import approved_path  # noqa: E402

GOOD_QUOTES = ("clob", "us_bbo", "us_book")          # same rule as grade.py:31
FROZEN_MODEL = "rw-m1.4-c0.88-b15"                    # agent.py FROZEN_MODEL (v18+)


class DataUnavailable(RuntimeError):
    pass


def _read(key):
    p = approved_path(key)
    if not os.path.exists(p):
        raise DataUnavailable(f"approved dataset '{key}' not found at {p}")
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise DataUnavailable(f"approved dataset '{key}' is empty")
    return rows, p


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if v == v else None


def calibration_rows(secs_left=None):
    """One row per (round, checkpoint) for the frozen 5m model: its P(Up), the live market bid/ask for Up,
    and the official winner. Rows lacking any of these are counted, not silently dropped."""
    checks, cpath = _read("checkpoints")
    results, rpath = _read("results")
    winner = {r["slug"]: r.get("winner") for r in results if r.get("winner") in ("Up", "Down")}
    out, skipped = [], {"not_frozen_model": 0, "bad_quote": 0, "no_winner": 0, "missing_value": 0, "duplicate": 0}
    seen = set()
    for r in checks:
        if r.get("model_id") != FROZEN_MODEL:
            skipped["not_frozen_model"] += 1
            continue
        if r.get("quote_src") not in GOOD_QUOTES:
            skipped["bad_quote"] += 1
            continue
        if r.get("slug") not in winner:
            skipped["no_winner"] += 1
            continue
        p, b, a, sl, ts = _f(r.get("model_up")), _f(r.get("up_bid")), _f(r.get("up_ask")), _f(r.get("secs_left")), _f(r.get("t_start"))
        if None in (p, b, a, sl, ts) or not (0 < b <= a < 1) or not (0 <= p <= 1):
            skipped["missing_value"] += 1
            continue
        if secs_left is not None and int(sl) != secs_left:
            continue
        key = (r["slug"], int(sl))
        if key in seen:
            skipped["duplicate"] += 1
            continue
        seen.add(key)
        out.append({"slug": r["slug"], "t_start": int(ts), "secs_left": int(sl), "model_up": p, "up_bid": b, "up_ask": a,
                    "mid": (a + b) / 2, "up_won": winner[r["slug"]] == "Up",
                    "decision_ts": int(ts) + 300 - int(sl), "outcome_ts": int(ts) + 300})
    out.sort(key=lambda r: (r["t_start"], -r["secs_left"]))
    return out, skipped, {"checkpoints": cpath, "results": rpath}
