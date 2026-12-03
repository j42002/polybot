"""Integrity checks every Quant Lab result must pass before its verdict can rise above INCONCLUSIVE.

Each check returns a list of failure codes (empty = pass). `validate` runs all of them on a result dict.
A result dict carries what the checks need, e.g.:
  {"n": 412, "costs_included": True, "fee_source": "...", "n_hypotheses": 2, "multiple_testing": "BH",
   "chronological_holdout": True, "rows": [{"feature_ts": .., "decision_ts": .., "outcome_ts": ..}, ...],
   "min_n": 100, "blocks": 9, "baseline": "market mid"}
"""


def lookahead(rows):
    bad = [i for i, r in enumerate(rows) if r.get("feature_ts") is not None and r.get("decision_ts") is not None
           and r["feature_ts"] > r["decision_ts"]]
    return [f"LOOKAHEAD: {len(bad)} rows use data from after the decision time"] if bad else []


def outcome_order(rows):
    bad = [i for i, r in enumerate(rows) if r.get("outcome_ts") is not None and r.get("decision_ts") is not None
           and r["outcome_ts"] <= r["decision_ts"]]
    return [f"LEAKAGE: {len(bad)} outcomes known at or before the decision"] if bad else []


def costs(res):
    if res.get("pnl_claimed") and not (res.get("costs_included") and res.get("fee_source")):
        return ["NO_COSTS: profit reported without fees from a named source"]
    return []


def sample(res):
    if res.get("n") is None:
        return ["MISSING_DATA: no sample size"]
    if res["n"] == 0:
        return ["MISSING_DATA: empty sample"]
    return [f"SMALL_SAMPLE: n={res['n']} < {res.get('min_n', 100)}"] if res["n"] < res.get("min_n", 100) else []


def multiple_testing(res):
    if res.get("n_hypotheses", 1) > 1 and res.get("multiple_testing") not in ("BH", "DSR", "BONFERRONI", "HOLM"):
        return [f"MULTIPLE_TESTING: {res['n_hypotheses']} hypotheses with no correction"]
    return []


def holdout(res):
    return [] if res.get("chronological_holdout") else ["NO_HOLDOUT: no chronological out-of-sample check"]


def dependence(res):
    if res.get("blocks") is not None and res["blocks"] < 5:
        return [f"FEW_BLOCKS: {res['blocks']} independent time blocks (< 5); intervals not trustworthy"]
    return []


def baseline(res):
    return [] if res.get("baseline") else ["NO_BASELINE: not compared with the market price or another baseline"]


def too_good(res):
    """Profitable-looking results that are implausible for their size are flagged for adversarial review."""
    wr, n = res.get("win_rate"), res.get("n") or 0
    if wr is not None and n and n < 300 and wr >= 0.9 and res.get("pnl_claimed"):
        return [f"IMPLAUSIBLE: win rate {wr:.0%} on n={n}; requires adversarial review before any verdict"]
    return []


CHECKS = (sample, costs, multiple_testing, holdout, dependence, baseline, too_good)


def validate(res):
    rows = res.get("rows") or []
    out = lookahead(rows) + outcome_order(rows)
    for c in CHECKS:
        out += c(res)
    return out
