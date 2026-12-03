"""Integrity checks every Quant Lab result must pass before its verdict can rise above INCONCLUSIVE.

Rule: MISSING EVIDENCE IS A FAILURE. A check passes only on recorded evidence, never on a self-reported flag.
A result dict carries the evidence, e.g.:
  {"n": 1900, "min_n": 100,
   "rows": [{"feature_ts": <recorded time the inputs were read>, "decision_ts": <nominal decision time>,
             "outcome_ts": <time the outcome became known>}, ...],
   "late_tolerance_s": 30,
   "n_hypotheses": 2, "adjusted_p": [..2 values..], "multiple_testing": "BH",
   "stability_blocks": [{"n": .., "mean_diff": ..}, ...],
   "blocks": 9, "baseline": "market mid", "baseline_score": 0.2078,
   "pnl_claimed": False, "fee_source": "...", "fee_coefficient": 0.11}
"""


TIMESTAMP_SEMANTICS = (
    "feature_ts is the time the row was RECORDED (e.g. checkpoints.csv logged_utc), not a proven acquisition time. "
    "Inputs are read before the row is written, so acquisition <= recording: recording before the outcome rules out "
    "look-ahead. Recording within the tolerance window on BOTH sides of the nominal decision time bounds staleness "
    "only as far as the bot reads and logs in one pass; per-input acquisition times are not logged (limitation).")


def timestamps(rows, late_tolerance_s=30, early_tolerance_s=30):
    """Uses recorded timestamps only. Rows lacking one are UNVERIFIED (a failure), not passed.
    Flags rows recorded after the outcome (LOOKAHEAD), too late (LATE_FEATURES) or too early (EARLY_FEATURES:
    the row cannot describe the market at its nominal decision time)."""
    if not rows:
        return ["UNVERIFIED_TIMESTAMPS: no per-row timestamp evidence"]
    out = []
    missing = sum(1 for r in rows if None in (r.get("feature_ts"), r.get("decision_ts"), r.get("outcome_ts")))
    if missing:
        out.append(f"UNVERIFIED_TIMESTAMPS: {missing} of {len(rows)} rows lack a recorded timestamp")
    ok = [r for r in rows if None not in (r.get("feature_ts"), r.get("decision_ts"), r.get("outcome_ts"))]
    leak = sum(1 for r in ok if r["feature_ts"] >= r["outcome_ts"])
    if leak:
        out.append(f"LOOKAHEAD: {leak} rows read inputs at or after the outcome was known")
    late = sum(1 for r in ok if r["feature_ts"] - r["decision_ts"] > late_tolerance_s)
    if late:
        out.append(f"LATE_FEATURES: {late} rows read more than {late_tolerance_s}s after their nominal decision time")
    early = sum(1 for r in ok if r["decision_ts"] - r["feature_ts"] > early_tolerance_s)
    if early:
        out.append(f"EARLY_FEATURES: {early} rows recorded more than {early_tolerance_s}s before their nominal decision time")
    order = sum(1 for r in ok if r["outcome_ts"] <= r["decision_ts"])
    if order:
        out.append(f"LEAKAGE: {order} outcomes known at or before the decision")
    return out


def costs(res):
    if res.get("pnl_claimed") and not (res.get("fee_source") and res.get("fee_coefficient") is not None):
        return ["NO_COSTS: profit reported without a named fee source and coefficient"]
    return []


def sample(res):
    if res.get("n") is None:
        return ["MISSING_DATA: no sample size"]
    if res["n"] == 0:
        return ["MISSING_DATA: empty sample"]
    return [f"SMALL_SAMPLE: n={res['n']} < {res.get('min_n', 100)}"] if res["n"] < res.get("min_n", 100) else []


def multiple_testing(res):
    k = res.get("n_hypotheses", 1)
    if k > 1:
        adj = res.get("adjusted_p")
        if res.get("multiple_testing") not in ("BH", "DSR", "BONFERRONI", "HOLM") or not adj or len(adj) != k:
            return [f"MULTIPLE_TESTING: {k} hypotheses without recorded adjusted p-values"]
    return []


def holdout(res):
    b = res.get("stability_blocks") or res.get("holdout_results")
    return [] if b else ["NO_HOLDOUT: no recorded chronological out-of-sample or stability results"]


def dependence(res):
    if res.get("blocks") is None:
        return ["UNVERIFIED_BLOCKS: number of independent time blocks not recorded"]
    if res["blocks"] < 5:
        return [f"FEW_BLOCKS: {res['blocks']} independent time blocks (< 5); intervals not trustworthy"]
    return []


def baseline(res):
    return [] if res.get("baseline") and res.get("baseline_score") is not None else \
        ["NO_BASELINE: no recorded score for the market price or another baseline"]


def too_good(res):
    wr, n = res.get("win_rate"), res.get("n") or 0
    if wr is not None and n and n < 300 and wr >= 0.9 and res.get("pnl_claimed"):
        return [f"IMPLAUSIBLE: win rate {wr:.0%} on n={n}; requires adversarial review before any verdict"]
    return []


CHECKS = (sample, costs, multiple_testing, holdout, dependence, baseline, too_good)


def validate(res):
    out = timestamps(res.get("rows") or [], res.get("late_tolerance_s", 30), res.get("early_tolerance_s", 30))
    for c in CHECKS:
        out += c(res)
    return out


# Backward-compatible names used by older tests.
def lookahead(rows):
    return [f for f in timestamps(rows) if f.startswith(("LOOKAHEAD", "UNVERIFIED"))] if rows else []


def outcome_order(rows):
    return [f for f in timestamps(rows) if f.startswith("LEAKAGE")] if rows else []
