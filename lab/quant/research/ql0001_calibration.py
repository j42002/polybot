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
v3 (after ChatGPT QC, PR #17): matched rounds at both checkpoints; significance by an exact day-level sign-flip
           randomization test (null-based) instead of an uncentered bootstrap tail; timestamps checked against the
           recorded logged_utc; per-checkpoint exclusions reported; folds relabelled as chronological stability
           blocks (the model is frozen, nothing is trained). v1 and v2 records are kept unchanged.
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

EXP_ID, VERSION = "QL-0001", 3   # v3: QC fixes (see header); v1, v2 kept unchanged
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


def sign_flip_p(d, day):
    """Exact one-sided randomization test: under H0 (no forecast difference) each UTC day's sum of differences
    is symmetric about zero, so flipping a day's sign is equally likely. p = share of all 2^k sign patterns whose
    mean is >= the observed mean (identity included). Monte Carlo above 20 days."""
    sums = defaultdict(float)
    for x, k in zip(d, day):
        sums[k] += x
    s = np.array([sums[k] for k in sorted(sums)])
    obs = s.sum()
    k = len(s)
    if k <= 20:
        signs = ((np.arange(2 ** k)[:, None] >> np.arange(k)) & 1) * 2 - 1
    else:
        signs = np.random.default_rng(SEED).choice([-1, 1], size=(200000, k))
        signs[0] = 1
    tot = signs @ s
    return float(np.mean(tot >= obs - 1e-15)), k


def analyse(rows):
    slugs = {sl: {r["slug"] for r in rows if r["secs_left"] == sl} for sl in CHECKPOINTS}
    matched = set.intersection(*slugs.values())
    if not matched:
        raise DataUnavailable("no rounds observed at both checkpoints")
    res = {"matching": {str(sl): {"available": len(slugs[sl]), "matched": len(matched)} for sl in CHECKPOINTS}}
    pvals = []
    for sl in CHECKPOINTS:
        rs = [r for r in rows if r["secs_left"] == sl and r["slug"] in matched]
        y = np.array([r["up_won"] for r in rs], dtype=float)
        pm, pk = np.array([r["model_up"] for r in rs]), np.array([r["mid"] for r in rs])
        d = brier(pk, y) - brier(pm, y)                    # > 0 means the model forecast better
        day = [datetime.fromtimestamp(r["t_start"], timezone.utc).strftime("%Y-%m-%d") for r in rs]
        boots, n_days = block_bootstrap(d, day)
        lo, hi = np.percentile(boots, [2.5, 97.5])
        p_flip, _ = sign_flip_p(d, day)
        centered = boots - boots.mean()
        p_boot = float((np.sum(centered >= d.mean()) + 1) / (len(boots) + 1))   # null-centred bootstrap (secondary)
        pvals.append(p_flip)
        blocks = []
        for sp in cv.purged_walk_forward_splits(len(rs), n_folds=5):
            rep = cv.detect_boundary_leakage(sp)
            blocks.append({"first_t_start": rs[sp.test[0]]["t_start"], "n": int(len(sp.test)),
                           "mean_diff": round(float(d[sp.test].mean()), 5), "split_clean": bool(rep.clean)})
        res[str(sl)] = {"n": len(rs), "days": n_days, "brier_model": round(float(brier(pm, y).mean()), 5),
                        "brier_market_mid": round(float(brier(pk, y).mean()), 5), "mean_diff": round(float(d.mean()), 5),
                        "ci95_diff_block_bootstrap": [round(float(lo), 5), round(float(hi), 5)],
                        "p_sign_flip_one_sided": round(p_flip, 5), "p_centered_bootstrap": round(p_boot, 5),
                        "stability_blocks_positive": sum(b["mean_diff"] > 0 for b in blocks),
                        "stability_blocks": blocks,
                        "stability_note": "chronological stability blocks of a FROZEN model (nothing trained); not walk-forward model validation",
                        "up_rate": round(float(y.mean()), 4), "avg_spread": round(float(np.mean([r["up_ask"] - r["up_bid"] for r in rs])), 4),
                        "calibration_model": calibration_table(pm, y), "calibration_market": calibration_table(pk, y)}
    bh = mt.benjamini_hochberg(pvals, fdr=0.05)
    for sl, adj, rej in zip(CHECKPOINTS, bh.adjusted_p_values, bh.rejected):
        res[str(sl)]["p_bh"] = round(float(adj), 5)
        res[str(sl)]["bh_rejects_null"] = bool(rej)
    return res


def propose(res):
    cps = [res[str(sl)] for sl in CHECKPOINTS]
    better = all(r["ci95_diff_block_bootstrap"][0] > 0 and r["bh_rejects_null"] and r["stability_blocks_positive"] >= 3 for r in cps)
    worse = all(r["ci95_diff_block_bootstrap"][1] < 0 for r in cps)
    return "PROMISING — UNCONFIRMED" if better else "REFUTED" if worse else "INCONCLUSIVE"


def run(out_dir=None, save=True):
    from security.sandbox import sandbox, LAB_OUT, require_launcher
    out_dir = out_dir or LAB_OUT
    if save:
        require_launcher(out_dir)
    commit = registry.code_commit()                       # read before the sandbox (it blocks subprocess)
    with sandbox(out_dir):
        try:
            rows, skipped, paths = calibration_rows()
            rows = [r for r in rows if r["secs_left"] in CHECKPOINTS]
            res = analyse(rows)
            matched = {r["slug"] for r in rows if r["secs_left"] == CHECKPOINTS[0]} & {r["slug"] for r in rows if r["secs_left"] == CHECKPOINTS[1]}
            rows = [r for r in rows if r["slug"] in matched]                 # analysed rows only
            failures = []
        except DataUnavailable as e:
            rows, skipped, paths, res, failures = [], {}, {}, {}, [f"MISSING_DATA: {e}"]
        cps = [res[str(sl)] for sl in CHECKPOINTS] if res else []
        checks = {"n": len(rows), "min_n": 100, "n_hypotheses": len(CHECKPOINTS), "multiple_testing": "BH",
                  "adjusted_p": [c["p_bh"] for c in cps], "stability_blocks": [b for c in cps for b in c["stability_blocks"]],
                  "baseline": "market mid at the same checkpoint",
                  "baseline_score": cps[0]["brier_market_mid"] if cps else None,
                  "blocks": min((c["days"] for c in cps), default=None), "pnl_claimed": False, "late_tolerance_s": 30,
                  # evidence = the RECORDED time each checkpoint row was logged, not the nominal decision time
                  "rows": [{"decision_ts": r["decision_ts"], "feature_ts": r["logged_ts"], "outcome_ts": r["outcome_ts"]} for r in rows]}
        failures += integrity.validate(checks)
        verdict = registry.final_verdict(propose(res) if res else "UNTESTED", "exploratory", failures)
        prov = json.load(open(os.path.join(QUANT, "vendor", "vibe_trading", "PROVENANCE.json")))
        rec = registry.Record(
            id=EXP_ID, version=VERSION, question=__doc__.split("Question")[1].split("Hypothesis")[0].strip(),
            hypothesis="Brier(frozen model P(Up)) < Brier(market mid), at 4:00 and at 3:30 left",
            rationale="a model with information beyond the price should forecast the official winner better than the price",
            fails_if="at either checkpoint: block-bootstrap 95% CI of Brier(market)-Brier(model) includes or is below 0, or BH-adjusted sign-flip p >= 0.05, or fewer than 3 of 4 chronological stability blocks favour the model",
            kind="exploratory",
            datasets=[{"key": k, "path": os.path.relpath(p, registry.ROOT), "sha256": registry.sha256_file(p),
                       "rows_used": len(rows), "filter": f"model_id={'rw-m1.4-c0.88-b15'}, quote_src in clob/us_bbo/us_book, official winner, one row per (round, checkpoint)"}
                      for k, p in paths.items()],
            code_commit=commit,
            methodology=["rounds MATCHED: only rounds with valid rows at both checkpoints",
                         "Brier score of P(Up) vs the official winner, model vs market mid ((bid+ask)/2) at the same checkpoint",
                         "primary significance: exact one-sided day-level sign-flip randomization test (null-based)",
                         f"interval: day-block percentile bootstrap ({B} resamples, seed {SEED}); secondary p from a null-centred bootstrap",
                         "Benjamini-Hochberg at FDR 5% across the two checkpoints on the sign-flip p-values (vendored Vibe-Trading multipletesting)",
                         "chronological stability blocks: 5 blocks via purged_walk_forward_splits, 4 scored, each split audited for boundary leakage; the model is frozen so nothing is trained",
                         "timestamp evidence: each row's recorded logged_utc must precede the round end and be within 30s of the nominal checkpoint",
                         "10-bin calibration tables for model and market"],
            limitations=["exploratory: the team has already seen these data; a confirmatory test needs new rounds and a preregistration",
                         "forecast accuracy only: says nothing about whether a quote was executable or profitable after fees",
                         "market mid includes the bid-ask spread's noise; the model saw the same moment's spot",
                         "two checkpoints of one round share an outcome; each checkpoint is analysed separately"],
            results={"by_checkpoint": {k: v for k, v in res.items() if k != "matching"}, "matching": res.get("matching"),
                     "exclusions": skipped},
            first_data_ts=min((r["t_start"] for r in rows), default=0),
            integrity={"failures": failures, "checks": [c.__name__ for c in integrity.CHECKS] + ["lookahead", "outcome_order"]},
            verdict=verdict, vendor={"commit": prov["commit"], "files": {k: v["sha256"] for k, v in prov["files"].items()}})
        path = registry.save(rec, out_dir) if save else None
    return rec, path


if __name__ == "__main__":
    rec, path = run()
    print(path)
    print(rec.verdict)
    print(json.dumps(rec.results["by_checkpoint"], indent=1)[:3000])
