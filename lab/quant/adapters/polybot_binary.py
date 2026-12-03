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


def _iso(x):
    from datetime import datetime
    try:
        return int(datetime.fromisoformat(str(x).replace("Z", "+00:00")).timestamp())
    except (TypeError, ValueError):
        return None


def calibration_rows(secs_left=None, t_min=None, t_max=None):
    """One row per (round, checkpoint) for the frozen 5m model: its P(Up), the live market bid/ask for Up,
    the official winner, and the RECORDED time the row was logged (logged_utc) as timestamp evidence.
    Every exclusion is counted per checkpoint (nothing is dropped silently). With t_min/t_max, only rounds with
    t_min <= t_start < t_max are seen and counted (a confirmatory window)."""
    checks, cpath = _read("checkpoints")
    results, rpath = _read("results")
    winner = {r["slug"]: r.get("winner") for r in results if r.get("winner") in ("Up", "Down")}
    out, seen = [], set()
    reasons = ("not_frozen_model", "bad_quote", "no_winner", "missing_value", "duplicate", "kept")
    by_cp, unparsable = {}, 0
    for r in checks:
        sl = _f(r.get("secs_left"))
        if sl is None:
            unparsable += 1
            continue
        sl = int(sl)
        t0 = _f(r.get("t_start"))
        if (t_min is not None or t_max is not None) and (t0 is None or (t_min is not None and t0 < t_min)
                                                         or (t_max is not None and t0 >= t_max)):
            continue
        c = by_cp.setdefault(sl, {k: 0 for k in ("seen",) + reasons})
        c["seen"] += 1
        if r.get("model_id") != FROZEN_MODEL:
            c["not_frozen_model"] += 1
            continue
        if r.get("quote_src") not in GOOD_QUOTES:
            c["bad_quote"] += 1
            continue
        if r.get("slug") not in winner:
            c["no_winner"] += 1
            continue
        p, b, a, ts = _f(r.get("model_up")), _f(r.get("up_bid")), _f(r.get("up_ask")), _f(r.get("t_start"))
        if None in (p, b, a, ts) or not (0 < b <= a < 1) or not (0 <= p <= 1):
            c["missing_value"] += 1
            continue
        key = (r["slug"], sl)
        if key in seen:
            c["duplicate"] += 1
            continue
        seen.add(key)
        c["kept"] += 1
        if secs_left is not None and sl != secs_left:
            continue
        out.append({"slug": r["slug"], "t_start": int(ts), "secs_left": sl, "model_up": p, "up_bid": b, "up_ask": a,
                    "mid": (a + b) / 2, "up_won": winner[r["slug"]] == "Up",
                    "decision_ts": int(ts) + 300 - sl, "outcome_ts": int(ts) + 300, "logged_ts": _iso(r.get("logged_utc"))})
    out.sort(key=lambda r: (r["t_start"], -r["secs_left"]))
    for c in by_cp.values():
        c["excluded_share"] = round(1 - c["kept"] / c["seen"], 4) if c["seen"] else None
    return out, {"by_checkpoint": dict(sorted(by_cp.items())), "unparsable_secs_left": unparsable}, \
        {"checkpoints": cpath, "results": rpath}
