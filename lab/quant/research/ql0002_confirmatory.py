"""QL-0002 (confirmatory): does the frozen 5m model's P(Up) beat the market mid 4:00 before the round ends,
on rounds nobody has seen? Method = lab/quant/prereg/QL-0002_DRAFT.md (to be approved as QL-0002.md).

Refuses to run until CONFIG carries an approved, owner-committed, hash-matched preregistration and a freeze date.
The analysis itself (`analyse`) is pure and tested on synthetic data (tests/test_quant_lab.py).

Primary sample: ALL valid 4:00 rows (frozen model, book quote, official winner) in the window — not only rounds
matched with 3:30. A day QUALIFIES with >= 100 such rows. The first 30 qualifying days after FREEZE_TS are the
sample; days after the 30th are never used. Maximum observation window: 60 calendar days from FREEZE_TS; with
fewer than 30 qualifying days by then, the run is INCOMPLETE (verdict INCONCLUSIVE).
Secondary (reported only): 3:30 on rounds matched with 4:00 within the sample days, BH with the primary.
"""
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
QUANT = os.path.dirname(HERE)
sys.path[:0] = [QUANT, HERE, os.path.join(QUANT, "vendor", "vibe_trading")]
from research import registry  # noqa: E402
from validation import integrity  # noqa: E402
import ql0001_calibration as q1  # noqa: E402  (scoring functions reused unchanged)
import crossvalidation as cv  # noqa: E402
import multipletesting as mt  # noqa: E402

EXP_ID, VERSION = "QL-0002", 1
CONFIG = {                     # set ONLY in the reviewed commit that records Jacob's approval
    "prereg": "",              # must be lab/quant/prereg/QL-0002.md
    "prereg_sha256": "",
    "freeze_ts": None,         # 00:00 UTC of the day after approval
    "root": None,              # repo root (tests use a temporary one)
}
MIN_DAYS, MIN_ROUNDS_PER_DAY, MAX_WINDOW_DAYS = 30, 100, 60
MAX_EXCLUDED, ALPHA, SEED = 0.20, 0.05, 20261203
PRIMARY, SECONDARY = 240, 210


class NotApproved(PermissionError):
    pass


def day_of(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d")


def analyse(rows, exclusions, freeze_ts):
    """Pure: rows from adapters.calibration_rows(t_min=freeze_ts, t_max=freeze_ts + 60 days)."""
    end = freeze_ts + MAX_WINDOW_DAYS * 86400
    win = [r for r in rows if freeze_ts <= r["t_start"] < end]
    prim_all = [r for r in win if r["secs_left"] == PRIMARY]
    per_day = defaultdict(list)
    for r in prim_all:
        per_day[day_of(r["t_start"])].append(r)
    qualifying = [d for d in sorted(per_day) if len(per_day[d]) >= MIN_ROUNDS_PER_DAY]
    sample_days = qualifying[:MIN_DAYS]
    flags = []
    if len(sample_days) < MIN_DAYS:
        flags.append(f"INCOMPLETE: {len(sample_days)} qualifying days within the {MAX_WINDOW_DAYS}-day window (need {MIN_DAYS})")
    ex = (exclusions.get("by_checkpoint") or {}).get(PRIMARY) or (exclusions.get("by_checkpoint") or {}).get(str(PRIMARY)) or {}
    share = ex.get("excluded_share")
    if share is None or share > MAX_EXCLUDED:
        flags.append(f"INCOMPLETE: primary exclusion share {share} exceeds {MAX_EXCLUDED} or is unknown")
    out = {"window": [freeze_ts, end], "qualifying_days_in_window": len(qualifying), "sample_days": sample_days,
           "primary_exclusions": ex, "flags": flags}
    if not sample_days:
        return out, [], flags
    prim = sorted((r for d in sample_days for r in per_day[d]), key=lambda r: r["t_start"])
    y = np.array([r["up_won"] for r in prim], float)
    dd = q1.brier([r["mid"] for r in prim], y) - q1.brier([r["model_up"] for r in prim], y)
    days = [day_of(r["t_start"]) for r in prim]
    p_flip, k = q1.sign_flip_p(dd, days)
    boots, _ = q1.block_bootstrap(dd, days)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    blocks = []
    for sp in cv.purged_walk_forward_splits(len(prim), n_folds=5):
        blocks.append({"first_t_start": prim[sp.test[0]]["t_start"], "n": int(len(sp.test)),
                       "mean_diff": round(float(dd[sp.test].mean()), 5), "split_clean": bool(cv.detect_boundary_leakage(sp).clean)})
    out["primary"] = {"checkpoint": PRIMARY, "n": len(prim), "days": k, "mean_diff": round(float(dd.mean()), 6),
                      "ci95_block_bootstrap": [round(float(lo), 6), round(float(hi), 6)], "p_sign_flip": round(p_flip, 6),
                      "stability_blocks": blocks, "stability_blocks_positive": sum(b["mean_diff"] > 0 for b in blocks),
                      "brier_model": round(float(q1.brier([r["model_up"] for r in prim], y).mean()), 6),
                      "brier_market_mid": round(float(q1.brier([r["mid"] for r in prim], y).mean()), 6)}
    prim_slugs = {r["slug"] for r in prim}
    sec = sorted((r for r in win if r["secs_left"] == SECONDARY and r["slug"] in prim_slugs and day_of(r["t_start"]) in set(sample_days)),
                 key=lambda r: r["t_start"])
    if sec:
        ys = np.array([r["up_won"] for r in sec], float)
        ds = q1.brier([r["mid"] for r in sec], ys) - q1.brier([r["model_up"] for r in sec], ys)
        ps, _ = q1.sign_flip_p(ds, [day_of(r["t_start"]) for r in sec])
        bh = mt.benjamini_hochberg([p_flip, ps], fdr=ALPHA)
        out["secondary_reported_only"] = {"checkpoint": SECONDARY, "n": len(sec), "mean_diff": round(float(ds.mean()), 6),
                                          "p_sign_flip": round(ps, 6), "p_bh_primary_secondary": [round(float(x), 6) for x in bh.adjusted_p_values]}
    used = prim + sec
    return out, used, flags


def propose(out, flags):
    p = out.get("primary")
    if not p or flags:
        return "INCONCLUSIVE"
    if p["p_sign_flip"] < ALPHA and p["ci95_block_bootstrap"][0] > 0 and p["stability_blocks_positive"] >= 3:
        return "REPLICATED IN SIMULATION"
    if p["ci95_block_bootstrap"][1] < 0:
        return "REFUTED"
    return "INCONCLUSIVE"


def run(out_dir=None, config=None):
    cfg = dict(CONFIG, **(config or {}))
    root = cfg["root"] or registry.ROOT
    if not cfg["prereg"] or cfg["freeze_ts"] is None:
        raise NotApproved("QL-0002 has no approved preregistration and no freeze date")
    approval = registry.verify_approval_commit(cfg["prereg"], root)          # git: before the sandbox
    pre = registry.prereg_failures(cfg["prereg"], cfg["prereg_sha256"], cfg["freeze_ts"], root, EXP_ID, approval)
    if pre:
        raise NotApproved(f"preregistration not valid: {pre}")
    commit = registry.code_commit()
    from security.sandbox import sandbox, LAB_OUT
    from adapters.polybot_binary import calibration_rows, DataUnavailable
    out_dir = out_dir or LAB_OUT
    with sandbox(out_dir):
        try:
            rows, exclusions, paths = calibration_rows(t_min=cfg["freeze_ts"], t_max=cfg["freeze_ts"] + MAX_WINDOW_DAYS * 86400)
            res, used, flags = analyse(rows, exclusions, cfg["freeze_ts"])
            failures = list(flags)
        except DataUnavailable as e:
            rows, exclusions, paths, res, used, failures = [], {}, {}, {}, [], [f"MISSING_DATA: {e}"]
        p = res.get("primary") or {}
        evidence = {"n": len(used), "min_n": MIN_DAYS * MIN_ROUNDS_PER_DAY, "n_hypotheses": 1,
                    "stability_blocks": p.get("stability_blocks"), "baseline": "market mid at 4:00",
                    "baseline_score": p.get("brier_market_mid"), "blocks": p.get("days"), "pnl_claimed": False,
                    "rows": [{"decision_ts": r["decision_ts"], "feature_ts": r["logged_ts"], "outcome_ts": r["outcome_ts"]} for r in used]}
        failures += integrity.validate(evidence)
        first = min((r["t_start"] for r in used), default=0)
        verdict = registry.final_verdict(propose(res, failures) if res else "UNTESTED", "confirmatory", failures,
                                         cfg["prereg"], cfg["prereg_sha256"], first, root, EXP_ID, approval)
        rec = registry.Record(
            id=EXP_ID, version=VERSION, question="Does the frozen 5m model's P(Up) beat the market mid at 4:00 left on unseen rounds?",
            hypothesis="mean[Brier(market mid) - Brier(model)] > 0 at 4:00 left", rationale="confirm QL-0001 v3's exploratory 4:00 result",
            fails_if="sign-flip p >= 0.05, or bootstrap lower bound <= 0, or < 3 of 4 stability blocks positive, or INCOMPLETE",
            kind="confirmatory",
            datasets=[{"key": k, "path": os.path.relpath(pth, root), "sha256": registry.sha256_file(pth), "rows_used": len(used),
                       "filter": "QL-0002 prereg §3"} for k, pth in paths.items()],
            code_commit=commit, methodology=["see prereg §5"], limitations=["forecast accuracy only; not a tradable edge"],
            results=res, integrity={"failures": failures, "timestamp_semantics": integrity.TIMESTAMP_SEMANTICS},
            verdict=verdict, prereg=cfg["prereg"], prereg_sha256=cfg["prereg_sha256"], first_data_ts=first, prereg_approval=approval)
        path = registry.save(rec, out_dir, root)
    return rec, path


if __name__ == "__main__":
    r, pth = run()
    print(pth, r.verdict)
