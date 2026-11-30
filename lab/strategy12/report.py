"""Strategy #1 evidence report from PredictionIntents + official outcomes. Deterministic; no network.

Every round stays in the denominator. P&L is per $10 at the recorded ask, after the recorded fee.
Fee sensitivity lines are separate and never merged. No probability exists in this strategy, so no Brier.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fees"))
import fee_registry as fr  # noqa: E402


def pnl(ask, won, coef, friction=0.0):
    return fr.pnl_10(ask, won, coef or 0.0, friction)


def coef(it):
    return 0.0 if it.fees_enabled is False else (it.fee_rate or 0.0)


def ci(xs):
    n = len(xs)
    if n < 2:
        return None
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return round(m - 1.96 * sd / math.sqrt(n), 2), round(m + 1.96 * sd / math.sqrt(n), 2)


def evaluate(intents, outs, block_s=86400):
    """intents: PredictionIntent list. outs: market_id -> {"winner", "recv_ts"}."""
    c = {"rounds_seen": len(intents), "eligible": 0, "signal": 0, "no_signal": 0, "missing_quote": 0, "stale_quote": 0,
         "outside_tolerance": 0, "trend_pending": 0, "missing_input": 0, "unresolved": 0, "invalid_outcome_before_prediction": 0,
         "wins": 0, "losses": 0}
    rows = []
    for it in intents:
        r = it.skip_reason
        c["signal"] += bool(it.side)
        c["no_signal"] += r in ("no_trend",)
        c["missing_quote"] += r == "no_quote"
        c["stale_quote"] += r == "stale_quote"
        c["outside_tolerance"] += r == "outside_decision_tolerance"
        c["trend_pending"] += r == "trend_definition_pending"
        c["missing_input"] += r == "missing_trend_input"
        if not it.eligible:
            continue
        c["eligible"] += 1
        o = outs.get(it.market_id)
        if not o or o.get("winner") not in ("Up", "Down"):
            c["unresolved"] += 1
            continue
        if float(o.get("recv_ts", 0)) <= it.observed_at:          # a result cannot precede the prediction
            c["invalid_outcome_before_prediction"] += 1
            continue
        won = o["winner"] == it.side
        c["wins" if won else "losses"] += 1
        rows.append((it, won))
    res = dict(c)
    n = len(rows)
    if n:
        p = [pnl(it.market_ask, w, coef(it)) for it, w in rows]
        be = [it.market_ask + (it.estimated_fee or 0) for it, _ in rows]
        eq = peak = dd = 0.0
        for x in p:
            eq += x; peak = max(peak, eq); dd = max(dd, peak - eq)
        blocks, buckets = {}, {}
        for (it, w), x in zip(rows, p):
            blocks.setdefault(int(it.round_start // block_s), []).append(x)
            b = "<60c" if it.market_ask < 0.6 else "60-75c" if it.market_ask < 0.75 else "75-85c" if it.market_ask < 0.85 else ">=85c"
            buckets.setdefault(b, []).append((x, w))
        res.update({
            "raw_win_rate": round(c["wins"] / n, 4), "avg_entry": round(sum(it.market_ask for it, _ in rows) / n, 4),
            "avg_breakeven": round(sum(be) / n, 4), "pnl_after_fee": round(sum(p), 2), "pnl_per_trade": round(sum(p) / n, 2),
            "ci95_per_trade": ci(p), "max_drawdown": round(dd, 2), "brier": "n/a (no probability in Strategy #1)",
            "avg_spread": round(sum(it.spread for it, _ in rows if it.spread is not None) / max(1, sum(it.spread is not None for it, _ in rows)), 4),
            "depth_known": sum(it.visible_depth != "DEPTH_UNKNOWN" for it, _ in rows),
            "missingness": round(1 - c["eligible"] / c["rounds_seen"], 4) if c["rounds_seen"] else None,
            "time_blocks": {k: {"n": len(v), "pnl": round(sum(v), 2)} for k, v in sorted(blocks.items())},
            "price_buckets": {k: {"n": len(v), "wins": sum(w for _, w in v), "pnl": round(sum(x for x, _ in v), 2)} for k, v in sorted(buckets.items())},
            "fee_sensitivity": {
                "A_recorded_fee": round(sum(p), 2),
                "B_zero_fee": round(sum(pnl(it.market_ask, w, 0.0) for it, w in rows), 2),
                "C_recorded_fee_plus_1c": round(sum(pnl(it.market_ask, w, coef(it), 0.01) for it, w in rows), 2),
                "D_historical_0095": round(sum(pnl(it.market_ask, w, 0.095) for it, w in rows), 2)},
        })
    return res
