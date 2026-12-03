"""Offline Loss Intelligence Audit: 5m v18+ frozen cohort. Existing committed records only; no API calls.

Owner-approved 2026-12-02 (issue #12). Reads data/tickets.csv, data/results.csv, data/checkpoints.csv,
data/closes.csv. Writes lab/research/LOSS_AUDIT_<date>.md and loss_audit.json. Changes nothing else.

Rules kept: quote availability is not an executable fill; correlation is not causation; prediction accuracy
is not profit. Splits are exploratory and never become filters or thresholds. SAFE (safe5) and legacy rows
are excluded from every number here.

  python lab/research/loss_audit.py          (from the repo root)
"""
import json
import math
import os
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [ROOT, os.path.join(ROOT, "lab", "fees")]
os.chdir(ROOT)
import grade  # noqa: E402
import fee_registry as fr  # noqa: E402

FEE = 0.095            # judged coefficient (frozen)
DELAYS = (5, 10, 20, 30)


def f(x):
    return grade.fnum(x)


def ci95(xs):
    n = len(xs)
    if n < 2:
        return None
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return [round(m - 1.96 * sd / math.sqrt(n), 2), round(m + 1.96 * sd / math.sqrt(n), 2)]


def rate(k, n):
    return round(k / n, 4) if n else None


def official(rows, results):
    """grade.py's own research section, parsed: the numbers this audit must reconcile to."""
    import re
    res = {r["slug"]: r for r in results}
    graded = [r for r in rows if r["slug"] in res and r.get("quote_src") in grade.GOOD_QUOTES]
    txt = "\n".join(grade.research_lines(graded, res, rows))
    g = lambda p, c=float: c(re.search(p, txt).group(1)) if re.search(p, txt) else None
    return {"rounds": g(r"\*\*Data:\*\* (\d+) settled rounds", int), "alerts": g(r"· (\d+) alerts", int),
            "delivered": g(r"alerts \((\d+) delivered\)", int), "trades": g(r"\*\*(\d+) simulated trades\*\*", int),
            "pnl": g(r"after fees:\*\* ([+-]\d+\.\d+)"), "avail": {d: g(rf"{d}s (\d+)/\d+", int) for d in DELAYS}}, res


def audit():
    rows = [r for r in grade.read_csv(grade.CHECKS) if (r.get("t_start") or "").isdigit() and r.get("secs_left")]
    results = grade.read_csv(grade.RESULTS)
    off, res = official(rows, results)
    t = grade.tickets_csv()                                         # v18+ only (grade.exp_only)
    won = lambda r: res.get(r["slug"], {}).get("winner")
    delivered = [r for r in t if str(r.get("delivered")) == "True"]
    trades = [r for r in t if r.get("result") in ("WIN", "LOSS")]
    known = [r for r in delivered if won(r) in ("Up", "Down")]
    right = [r for r in known if r["side"] == won(r)]

    # 0 reconciliation
    rec = {"alerts": (len(t), off["alerts"]), "delivered": (len(delivered), off["delivered"]),
           "trades": (len(trades), off["trades"]),
           "pnl": (round(sum(f(r["pnl10"]) or 0 for r in trades), 2), off["pnl"])}
    for d in DELAYS:
        rec[f"avail_{d}s"] = (sum(r.get(f"status_{d}") == "FILLABLE" for r in t if r.get("status_30")), off["avail"][d])

    # 1 signal correctness vs price-implied break-even (all delivered alerts with a known winner)
    be_alert = [fr.fee_per_share(f(r["price"]), FEE) + f(r["price"]) for r in known]
    hyp = [fr.pnl_10(f(r["price"]), r["side"] == won(r), FEE) for r in known]
    sig = {"delivered_known": len(known), "right": len(right), "right_rate": rate(len(right), len(known)),
           "avg_breakeven_at_alert_price": round(sum(be_alert) / len(be_alert), 4) if be_alert else None,
           "hypothetical_pnl_all_at_alert_price": round(sum(hyp), 2),
           "note": "Hypothetical: every delivered alert filled at its alert price. Not executable; an upper bound."}

    # 2 quote availability and outcome-dependent selection
    av = {}
    for d in DELAYS:
        w = [r for r in known if r.get(f"status_{d}")]
        a = [r for r in w if r.get(f"status_{d}") == "FILLABLE"]
        ar, aw = [r for r in a if r["side"] == won(r)], [r for r in a if r["side"] != won(r)]
        wr = [r for r in w if r["side"] == won(r)]
        ww = [r for r in w if r["side"] != won(r)]
        asks = [f(r.get(f"ask_{d}")) for r in a if f(r.get(f"ask_{d}"))]
        pn = [f(r.get(f"pnl10_{d}")) for r in a if f(r.get(f"pnl10_{d}")) is not None]
        av[d] = {"watched": len(w), "available": len(a), "right_among_available": rate(len(ar), len(a)),
                 "avail_rate_if_right": rate(len(ar), len(wr)), "avail_rate_if_wrong": rate(len(aw), len(ww)),
                 "avg_ask_available": round(sum(asks) / len(asks), 4) if asks else None,
                 "pnl_available_cohort": round(sum(pn), 2), "n_pnl": len(pn)}
    common = [r for r in trades if all(f(r.get(f"pnl10_{d}")) is not None for d in DELAYS)]
    same = {d: round(sum(f(r[f"pnl10_{d}"]) for r in common), 2) for d in DELAYS}
    gone = [r for r in known if r.get("status_5") == "FILLABLE" and r.get("status_30") and r.get("status_30") != "FILLABLE"]
    drift = {"right": [], "wrong": []}
    for r in known:
        a5, a30 = f(r.get("ask_5")), f(r.get("ask_30"))
        if a5 is not None and a30 is not None:
            drift["right" if r["side"] == won(r) else "wrong"].append(a30 - a5)
    sel = {"by_delay": av, "common_cohort_n": len(common), "common_cohort_pnl": same,
           "gone_5_to_30": len(gone), "gone_right": sum(r["side"] == won(r) for r in gone),
           "ask_move_5_to_30_right": round(sum(drift["right"]) / len(drift["right"]), 4) if drift["right"] else None,
           "ask_move_5_to_30_wrong": round(sum(drift["wrong"]) / len(drift["wrong"]), 4) if drift["wrong"] else None}

    # 3 P&L per trade and per delivered signal (no trade = 0)
    pn = [f(r["pnl10"]) or 0 for r in trades]
    tw = [r for r in trades if r["result"] == "WIN"]
    be_fill = [grade.breakeven(f(r["fill_price"]), FEE) for r in trades if r.get("fill_price")]
    pnl = {"trades": len(trades), "wins": len(tw), "win_rate": rate(len(tw), len(trades)),
           "avg_fill": round(sum(f(r["fill_price"]) for r in trades) / len(trades), 4) if trades else None,
           "avg_breakeven_at_fill": round(sum(be_fill) / len(be_fill), 4) if be_fill else None,
           "total": round(sum(pn), 2), "per_trade": round(sum(pn) / len(pn), 2) if pn else None, "ci95_per_trade": ci95(pn),
           "per_delivered_signal": round(sum(pn) / len(delivered), 3) if delivered else None,
           "avg_win": round(sum(f(r["pnl10"]) for r in tw) / len(tw), 2) if tw else None,
           "avg_loss": round(sum(f(r["pnl10"]) for r in trades if r["result"] == "LOSS") / max(1, len(trades) - len(tw)), 2)}
    pnl["fill_minus_alert_price"] = round(sum(f(r["fill_price"]) - f(r["price"]) for r in trades) / len(trades), 4) if trades else None
    pnl["right_rate_trades_vs_all_delivered"] = [pnl["win_rate"], sig["right_rate"]]

    # sensitivities (same trades; separate numbers, never merged)
    sens = {}
    for k, c, fr_ in (("official_0095", 0.095, 0), ("observed_011", 0.11, 0), ("zero_fee", 0.0, 0), ("011_plus_1c", 0.11, 0.01)):
        sens[k] = round(sum(fr.pnl_10(f(r["fill_price"]), r["result"] == "WIN", c, fr_) for r in trades), 2)

    # 4 timestamps, stale/missing, settlement
    lat = sorted(f(r["t_sent"]) - f(r["t_decide"]) for r in delivered if f(r.get("t_sent")) and f(r.get("t_decide")))
    lag = sorted(f(r["spot_lag_ms"]) for r in t if f(r.get("spot_lag_ms")) is not None)
    exp_s = sorted(f(r["expired_s"]) for r in t if f(r.get("expired_s")) is not None)
    med = lambda xs: xs[len(xs) // 2] if xs else None
    st = grade.settlement_stats(res)
    p = st["pairs"]
    tim = {"decide_to_sent_s_median": round(med(lat), 3) if lat else None, "decide_to_sent_s_max": round(lat[-1], 3) if lat else None,
           "spot_lag_ms_median": med(lag), "expired_within_s_median": med(exp_s), "expired_n": len(exp_s),
           "status_counts": {s: sum(r.get("status") == s for r in t) for s in sorted({r.get("status") for r in t})},
           "unresolved_delivered": len(delivered) - len(known),
           "settlement_wrong": sum(x["wrong"] for x in p), "settlement_valid": len(p),
           "settlement_missing": st["invalid_sampling"] + st["not_settled"] + st["no_settle_price"],
           "trade_rounds_with_settlement_disagreement": "not identifiable (settlement pairs carry no market id)",
           "note": "Grading uses the official settlementPx; the Coinbase disagreement affects the live signal input, not the score."}

    # 5 exploratory uncertainty: chronological blocks, price buckets, checkpoint
    ts = sorted(trades, key=lambda r: int(r["t_start"]))
    k = 4
    blocks = []
    for i in range(k):
        part = ts[i * len(ts) // k:(i + 1) * len(ts) // k]
        xs = [f(r["pnl10"]) or 0 for r in part]
        blocks.append({"block": i + 1, "n": len(part), "from": part[0]["sent_utc"][:10] if part else "", "to": part[-1]["sent_utc"][:10] if part else "",
                       "pnl": round(sum(xs), 2), "wins": sum(r["result"] == "WIN" for r in part), "ci95_per_trade": ci95(xs)})
    def bucket(p):
        return "<45c" if p < 0.45 else "45-55c" if p < 0.55 else "55-65c" if p < 0.65 else ">=65c"
    pb, cp = {}, {}
    for r in trades:
        pb.setdefault(bucket(f(r["fill_price"])), []).append(r)
        cp.setdefault(str(r.get("secs_left") or "?"), []).append(r)
    summ = lambda g: {k_: {"n": len(v), "wins": sum(r["result"] == "WIN" for r in v), "pnl": round(sum(f(r["pnl10"]) or 0 for r in v), 2)}
                      for k_, v in sorted(g.items())}
    expl = {"chronological_blocks": blocks, "price_buckets": summ(pb), "checkpoint_secs_left": summ(cp),
            "label": "EXPLORATORY: small cells, descriptive only, never a filter or threshold"}
    return {"reconcile": rec, "signal": sig, "selection": sel, "pnl": pnl, "sensitivity": sens, "timing": tim, "exploratory": expl}


def sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
    except Exception:
        return "unknown"


def main():
    a = audit()
    a["input_commit"] = sha()
    a["snapshot_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    json.dump(a, open(os.path.join(ROOT, "lab", "research", "loss_audit.json"), "w"), indent=1, default=str)
    print(json.dumps(a, indent=1, default=str))
    return a


if __name__ == "__main__":
    main()
