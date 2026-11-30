"""Polymarket-only future-category scorer. Read-only, offline. No strategies here: this ranks where research
is *possible*, not where an edge exists. High volume is not edge. Weather is excluded by owner decision.

Each dimension is scored 0-2 (0 bad, 1 mixed, 2 good) or None = unknown. Unknowns are never guessed:
they lower coverage, and a category below 60% coverage is ranked UNSCORED.

  python lab/categories/category_scan.py    print the ranking from CATEGORIES below
"""
import sys

EXCLUDED = {"weather"}
DIMENSIONS = {   # weight
    "official_availability_us": 3,   # listed on Polymarket US (the venue we can legally observe/trade later)
    "market_frequency": 2, "resolution_clarity": 3, "fee_known": 1, "spread": 2, "depth": 2,
    "settlement_latency": 1, "free_external_data": 2, "data_licensing": 1, "reproducibility": 2,
    "manipulation_resistance": 1, "preregistrable": 2, "sample_speed": 2, "calibration_research": 1,
}

# Evidence labels: A official/raw, B scholarly, C public claim/research note, D anecdote. None = not yet measured.
CATEGORIES = {
    "btc_15m": {"label": "A", "season": "always", "official_availability_us": 2, "market_frequency": 2, "resolution_clarity": 2,
                "fee_known": 2, "spread": None, "depth": None, "settlement_latency": 2, "free_external_data": 2,
                "data_licensing": 2, "reproducibility": 2, "manipulation_resistance": 1, "preregistrable": 2, "sample_speed": 2,
                "calibration_research": 2, "note": "existing infrastructure; fee 0.11 observed; spread/depth not yet recorded"},
    "eth_short": {"label": "C", "season": "always", "official_availability_us": None, "market_frequency": 2, "resolution_clarity": 2,
                  "fee_known": None, "spread": None, "depth": None, "settlement_latency": 2, "free_external_data": 2,
                  "data_licensing": 2, "reproducibility": 2, "manipulation_resistance": 1, "preregistrable": 2, "sample_speed": 2,
                  "calibration_research": 2, "note": "replication venue only: same frozen rule, never tuned separately"},
    "sol_short": {"label": "C", "season": "always", "official_availability_us": None, "market_frequency": 2, "resolution_clarity": 2,
                  "fee_known": None, "spread": None, "depth": None, "settlement_latency": 2, "free_external_data": 2,
                  "data_licensing": 2, "reproducibility": 2, "manipulation_resistance": 1, "preregistrable": 2, "sample_speed": 2,
                  "calibration_research": 2, "note": "replication venue only"},
    "nba_games": {"label": "C", "season": "Oct-Jun", "official_availability_us": None, "market_frequency": 2, "resolution_clarity": 2,
                  "fee_known": None, "spread": None, "depth": None, "settlement_latency": 1, "free_external_data": 1,
                  "data_licensing": 1, "reproducibility": 1, "manipulation_resistance": 2, "preregistrable": 2, "sample_speed": 1,
                  "calibration_research": 2, "note": "first study = market calibration only; free injury/lineup data is the blocker"},
    "mlb_games": {"label": "C", "season": "Mar-Oct (off-season now)", "official_availability_us": None, "market_frequency": 2,
                  "resolution_clarity": 2, "fee_known": None, "spread": None, "depth": None, "settlement_latency": 1,
                  "free_external_data": 1, "data_licensing": 1, "reproducibility": 1, "manipulation_resistance": 2, "preregistrable": 2,
                  "sample_speed": 0, "calibration_research": 2, "note": "off-season: sample speed 0 until spring"},
    "politics_econ": {"label": "C", "season": "event-driven", "official_availability_us": None, "market_frequency": 0,
                      "resolution_clarity": 1, "fee_known": None, "spread": None, "depth": None, "settlement_latency": 0,
                      "free_external_data": 1, "data_licensing": 1, "reproducibility": 1, "manipulation_resistance": 1,
                      "preregistrable": 1, "sample_speed": 0, "calibration_research": 1, "note": "few repeats; slow samples"},
    "weather": {"label": "-", "note": "excluded by owner decision"},
}


def score(c):
    if c.get("_name") in EXCLUDED:
        return {"state": "EXCLUDED"}
    known = {k: c.get(k) for k in DIMENSIONS if c.get(k) is not None}
    wsum = sum(DIMENSIONS.values())
    cover = sum(DIMENSIONS[k] for k in known) / wsum
    if cover < 0.6:
        return {"state": "UNSCORED", "coverage": round(cover, 2)}
    pts = sum(DIMENSIONS[k] * v for k, v in known.items()) / (2 * sum(DIMENSIONS[k] for k in known))
    return {"state": "SCORED", "score": round(100 * pts), "coverage": round(cover, 2),
            "unknown": sorted(k for k in DIMENSIONS if c.get(k) is None)}


def rank(cats=CATEGORIES):
    out = []
    for name, c in cats.items():
        s = score({**c, "_name": name})
        out.append((name, s, c))
    order = {"SCORED": 0, "UNSCORED": 1, "EXCLUDED": 2}
    return sorted(out, key=lambda t: (order[t[1]["state"]], -t[1].get("score", 0), -t[1].get("coverage", 0)))


if __name__ == "__main__":
    for name, s, c in rank():
        print(f"{name:14} {s['state']:9} score={s.get('score', '-'):>3} coverage={s.get('coverage', '-')} "
              f"[{c.get('label')}] {c.get('note', '')}")
    sys.exit(0)
