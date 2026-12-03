"""QL-0001 (exploratory): is the frozen 5m model's P(Up) better calibrated than the market's own price?

Question   The loss audit found the bot's picks right 59.6% vs a 50.8% price break-even, yet the trades lose.
           Before blaming execution alone: across ALL rounds (not only alerts, so no selection), does the
           frozen model's probability beat the market mid as a forecast of the official winner?
Hypothesis Brier(model) < Brier(market mid), separately at each checkpoint (H1: 4:00 left, H2: 3:30 left).
Rationale  If the model carries information the price lacks, its forecasts should score better than the price.
Fails if   The block-bootstrap 95% interval of [Brier(market) - Brier(model)] includes or lies below zero,
           or the advantage holds in fewer than 3 of the 4 walk-forward test folds.
Baseline   The market mid = (bid + ask) / 2 for Up at the same checkpoint. Official settlement only.
Status     Exploratory: run on data already seen by the team. Its best possible verdict is PROMISING — UNCONFIRMED.
No P&L is claimed here: this is forecast accuracy, not tradability.
"""
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
QUANT = os.path.dirname(HERE)
sys.path[:0] = [QUANT, os.path.join(QUANT, "vendor", "vibe_trading")]
from adapters.polybot_binary import calibration_rows, DataUnavailable  # noqa: E402
from research import registry  # noqa: E402
from validation import integrity  # noqa: E402
import crossvalidation as cv  # noqa: E402  (vendored, Vibe-Trading 7ee39fc)
import multipletesting as mt  # noqa: E402  (vendored, Vibe-Trading 7ee39fc)
import json  # noqa: E402

EXP_ID, VERSION = "QL-0001", 2   # v2: rows_used counts analysed rows; fold wording (v1 kept unchanged)
CHECKPOINTS = (240, 210)
SEED, B = 20261203, 5000


def brier(p, y):
    return (np.asarray(p) - np.asarray(y, dtype=float)) ** 2


def block_bootstrap(d, day, seed=SEED, b=B):
    """Resample whole UTC days with replacement: rounds in one day are not independent."""
    rng = np.random.default_rng(seed)
    days = sorted(set(day))
    idx = defaultdict(list)
    for i, k in enumerate(day):
        idx[k].append(i)
    groups = [np.asarray(idx[k]) for k in days]
    means = np.empty(b)
    for j in range(b):
        pick = rng.integers(0, len(groups), len(groups))
        sel = np.concatenate([groups[g] for g in pick])
        means[j] = d[sel].mean()
    return means, len(days)


def calibration_table(p, y, bins=10):
    edges = np.linspace(0, 1, bins + 1)
    out = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (p >= lo) & ((p < hi) if hi < 1 else (p <= hi))
        if m.sum():
            out.append({"bin": f"{lo:.1f}-{hi:.1f}", "n": int(m.sum()), "mean_p": round(float(p[m].mean()), 4),
                        "freq_up": round(float(y[m].mean()), 4)})
    return out


def analyse(rows):
    res = {}
    pvals = []
    for sl in CHECKPOINTS:
        rs = [r for r in rows if r["secs_left"] == sl]
        if not rs:
            raise DataUnavailable(f"no rows at checkpoint {sl}s")
        y = np.array([r["up_won"] for r in rs], dtype=float)
        pm, pk = np.array([r["model_up"] for r in rs]), np.array([r["mid"] for r in rs])
        d = brier(pk, y) - brier(pm, y)                    # > 0 means the model forecast better
        day = [datetime.fromtimestamp(r["t_start"], timezone.utc).strftime("%Y-%m-%d") for r in rs]
        boots, n_days = block_bootstrap(d, day)
        lo, hi = np.percentile(boots, [2.5, 97.5])
        p_one = float((np.sum(boots <= 0) + 1) / (len(boots) + 1))   # one-sided: H0 model no better
        pvals.append(p_one)
        folds = []
        for s in cv.purged_walk_forward_splits(len(rs), n_folds=5):
            rep = cv.detect_boundary_leakage(s)
            folds.append({"test_first": rs[s.test[0]]["t_start"], "n": int(len(s.test)),
                          "mean_diff": round(float(d[s.test].mean()), 5), "clean": bool(rep.clean)})
        # model probability is fixed (frozen), so folds test stability over time, not refitting
        res[str(sl)] = {"n": len(rs), "days": n_days, "brier_model": round(float(brier(pm, y).mean()), 5),
                        "brier_market_mid": round(float(brier(pk, y).mean()), 5), "mean_diff": round(float(d.mean()), 5),
                        "ci95_diff": [round(float(lo), 5), round(float(hi), 5)], "p_one_sided": round(p_one, 5),
                        "folds_positive": sum(f["mean_diff"] > 0 for f in folds), "folds": folds,
                        "up_rate": round(float(y.mean()), 4), "avg_spread": round(float(np.mean([r["up_ask"] - r["up_bid"] for r in rs])), 4),
                        "calibration_model": calibration_table(pm, y), "calibration_market": calibration_table(pk, y)}
    bh = mt.benjamini_hochberg(pvals, fdr=0.05)
    for sl, adj, rej in zip(CHECKPOINTS, bh.adjusted_p_values, bh.rejected):
        res[str(sl)]["p_bh"] = round(float(adj), 5)
        res[str(sl)]["bh_rejects_null"] = bool(rej)
    return res


def propose(res):
    better = all(r["ci95_diff"][0] > 0 and r["bh_rejects_null"] and r["folds_positive"] >= 3 for r in res.values())
    worse = all(r["ci95_diff"][1] < 0 for r in res.values())
    return "PROMISING — UNCONFIRMED" if better else "REFUTED" if worse else "INCONCLUSIVE"


def run(out_dir=None, save=True):
    from security.sandbox import sandbox, LAB_OUT
    out_dir = out_dir or LAB_OUT
    commit = registry.code_commit()                       # read before the sandbox (it blocks subprocess)
    with sandbox(out_dir):
        try:
            rows, skipped, paths = calibration_rows()
            rows = [r for r in rows if r["secs_left"] in CHECKPOINTS]      # analysed rows only
            res = analyse(rows)
            failures = []
        except DataUnavailable as e:
            rows, skipped, paths, res, failures = [], {}, {}, {}, [f"MISSING_DATA: {e}"]
        checks = {"n": len(rows), "min_n": 100, "n_hypotheses": len(CHECKPOINTS), "multiple_testing": "BH",
                  "chronological_holdout": True, "baseline": "market mid at the same checkpoint",
                  "blocks": min((r["days"] for r in res.values()), default=None), "pnl_claimed": False,
                  "rows": [{"decision_ts": r["decision_ts"], "feature_ts": r["decision_ts"], "outcome_ts": r["outcome_ts"]} for r in rows]}
        failures += integrity.validate(checks)
        verdict = registry.final_verdict(propose(res) if res else "UNTESTED", "exploratory", failures)
        prov = json.load(open(os.path.join(QUANT, "vendor", "vibe_trading", "PROVENANCE.json")))
        rec = registry.Record(
            id=EXP_ID, version=VERSION, question=__doc__.split("Question")[1].split("Hypothesis")[0].strip(),
            hypothesis="Brier(frozen model P(Up)) < Brier(market mid), at 4:00 and at 3:30 left",
            rationale="a model with information beyond the price should forecast the official winner better than the price",
            fails_if="bootstrap 95% CI of Brier(market)-Brier(model) includes or is below 0, or fewer than 3 of the 4 walk-forward test folds favour the model (5 blocks; the first only trains)",
            kind="exploratory",
            datasets=[{"key": k, "path": os.path.relpath(p, registry.ROOT), "sha256": registry.sha256_file(p),
                       "rows_used": len(rows), "filter": f"model_id={'rw-m1.4-c0.88-b15'}, quote_src in clob/us_bbo/us_book, official winner, one row per (round, checkpoint)"}
                      for k, p in paths.items()],
            code_commit=commit,
            methodology=["Brier score of P(Up) vs the official winner, model vs market mid ((bid+ask)/2) at the same checkpoint",
                         f"95% interval by day-block bootstrap ({B} resamples, seed {SEED}); one-sided p from the same resamples",
                         "Benjamini-Hochberg at FDR 5% across the two checkpoints (vendored Vibe-Trading multipletesting)",
                         "purged walk-forward split into 5 chronological blocks = 4 test folds (vendored Vibe-Trading crossvalidation), each audited for boundary leakage",
                         "10-bin calibration tables for model and market"],
            limitations=["exploratory: the team has already seen these data; a confirmatory test needs new rounds and a preregistration",
                         "forecast accuracy only: says nothing about whether a quote was executable or profitable after fees",
                         "market mid includes the bid-ask spread's noise; the model saw the same moment's spot",
                         "two checkpoints of one round share an outcome; each checkpoint is analysed separately"],
            results={"by_checkpoint": res, "skipped": skipped},
            integrity={"failures": failures, "checks": [c.__name__ for c in integrity.CHECKS] + ["lookahead", "outcome_order"]},
            verdict=verdict, vendor={"commit": prov["commit"], "files": {k: v["sha256"] for k, v in prov["files"].items()}})
        path = registry.save(rec, out_dir) if save else None
    return rec, path


if __name__ == "__main__":
    rec, path = run()
    print(path)
    print(rec.verdict)
    print(json.dumps({k: {x: v[x] for x in ("n", "days", "brier_model", "brier_market_mid", "mean_diff", "ci95_diff", "p_bh", "folds_positive")}
                      for k, v in rec.results["by_checkpoint"].items()}, indent=1))
