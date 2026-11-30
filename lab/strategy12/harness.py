"""Strategy #1 harness: Polymarket US BTC 15m "12-minute method". NO COLLECTION, NO ORDERS.

The rule, exactly as given: at 12:00 elapsed (3:00 left), predict UP if BTC is trending up,
DOWN if trending down. Nothing else (no caps, filters, indicators, sizing or skips beyond data health).

"Trending" is undefined in the source. TREND_DEFINITION stays PENDING_OWNER_APPROVAL until Jacob picks
one candidate in writing. Until then `decide()` refuses to produce a signal on the judged path;
candidate rules can only be exercised explicitly (tests, offline replay of synthetic data).

A strategy returns a PredictionIntent. It has no credentials, no Discord, no order method.
"""
from dataclasses import dataclass, field, asdict
import json

EXPERIMENT_ID = "S1-BTC15M-12MIN"
STRATEGY_VERSION = "s1-draft-0"
TREND_DEFINITION = "PENDING_OWNER_APPROVAL"     # set only by an owner-approved prereg commit
DECISION_S = 720                                # 12:00 elapsed
WINDOW_S = 900
TOLERANCE_S = 10                                # draft: fire only inside [710, 730] s elapsed
MAX_QUOTE_AGE_MS = 5000                         # draft: older quotes are STALE, never used
LIVE_EXECUTION = False                          # there is no execution adapter; see tests/test_safety.py


@dataclass
class PredictionIntent:
    experiment_id: str
    strategy_version: str
    market_id: str
    observed_at: float
    round_start: int
    round_end: int
    seconds_elapsed: float
    seconds_remaining: float
    trend_definition_version: str
    side: str = ""                    # "Up" / "Down" / "" when no signal
    condition_id: str = ""
    token_ids: list = field(default_factory=list)
    signal_inputs: dict = field(default_factory=dict)
    market_bid: float = None
    market_ask: float = None
    spread: float = None
    visible_depth: object = "DEPTH_UNKNOWN"     # never synthesized
    fees_enabled: bool = None
    fee_rate: float = None
    estimated_fee: float = None
    quote_age_ms: float = None
    quote_source: str = ""
    data_health: str = "OK"
    eligible: bool = False
    skip_reason: str = ""

    def to_json(self):
        return json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))


# ---- candidate trend definitions (documented, NOT selected) ----
# Each takes the decision-time inputs and returns "Up", "Down" or "" (no trend).
def t1_lean(x):                     # BTC at T vs the official price-to-beat
    if x.get("btc_t") is None or x.get("price_to_beat") is None:
        return None
    return "Up" if x["btc_t"] >= x["price_to_beat"] else "Down"


def t2_momentum60(x):               # BTC at T vs BTC 60s earlier
    if x.get("btc_t") is None or x.get("btc_t_60") is None:
        return None
    d = x["btc_t"] - x["btc_t_60"]
    return "Up" if d > 0 else "Down" if d < 0 else ""


def t3_agree(x):                    # both of the above agree
    a, b = t1_lean(x), t2_momentum60(x)
    if a is None or b is None:
        return None
    return a if a == b else ""


def t4_slope12(x):                  # sign of the least-squares slope of BTC over the 12 elapsed minutes
    pts = x.get("btc_path") or []
    if len(pts) < 3:
        return None
    n = len(pts); mx = (n - 1) / 2; my = sum(pts) / n
    s = sum((i - mx) * (p - my) for i, p in enumerate(pts))
    return "Up" if s > 0 else "Down" if s < 0 else ""


def t5_market_favourite(x):         # the side the market prices above 50c at T
    up = x.get("up_mid")
    if up is None:
        return None
    return "Up" if up > 0.5 else "Down" if up < 0.5 else ""


CANDIDATES = {"T1_LEAN": t1_lean, "T2_MOMENTUM60": t2_momentum60, "T3_AGREE": t3_agree,
              "T4_SLOPE12": t4_slope12, "T5_MARKET_FAVOURITE": t5_market_favourite}


def fee_for(price, fee_rate, fees_enabled):
    if price is None or fee_rate is None or fees_enabled is False:
        return 0.0 if fees_enabled is False else None
    return round(fee_rate * price * (1 - price), 6)


def decide(snap, rule=None, judged=True):
    """snap: decision-time state built ONLY from observations received at or before observed_at.
    judged=True refuses to signal while TREND_DEFINITION is pending (the owner gate)."""
    rs, obs = int(snap["round_start"]), float(snap["observed_at"])
    el = obs - rs
    rule_id = TREND_DEFINITION if judged else (rule or TREND_DEFINITION)
    it = PredictionIntent(EXPERIMENT_ID, STRATEGY_VERSION, snap["market_id"], obs, rs, rs + WINDOW_S,
                          round(el, 3), round(WINDOW_S - el, 3), rule_id,
                          condition_id=snap.get("condition_id", ""), token_ids=list(snap.get("token_ids") or []),
                          fees_enabled=snap.get("fees_enabled"), fee_rate=snap.get("fee_rate"),
                          quote_source=snap.get("quote_source", ""))
    if snap.get("depth") is not None:
        it.visible_depth = snap["depth"]
    if abs(el - DECISION_S) > TOLERANCE_S:
        it.skip_reason, it.data_health = "outside_decision_tolerance", "TIMING"
        return it
    if rule_id not in CANDIDATES:
        it.skip_reason = "trend_definition_pending"
        return it
    inputs = {k: snap.get(k) for k in ("btc_t", "btc_t_60", "price_to_beat", "up_mid") if snap.get(k) is not None}
    if snap.get("btc_path"):
        inputs["btc_path_n"] = len(snap["btc_path"])
    it.signal_inputs = inputs
    side = CANDIDATES[rule_id](snap)
    if side is None:
        it.skip_reason, it.data_health = "missing_trend_input", "MISSING"
        return it
    if side == "":
        it.skip_reason = "no_trend"
        return it
    it.side = side
    q = snap.get("quote") or {}
    age = q.get("age_ms")
    it.quote_age_ms = age
    if not q or q.get("ask_up") is None:
        it.skip_reason, it.data_health = "no_quote", "MISSING"
        return it
    if age is None or age > MAX_QUOTE_AGE_MS:
        it.skip_reason, it.data_health = "stale_quote", "STALE"
        return it
    ask = q["ask_up"] if side == "Up" else q.get("ask_down")
    bid = q.get("bid_up") if side == "Up" else q.get("bid_down")
    if ask is None or not 0 < ask < 1:
        it.skip_reason, it.data_health = "no_quote", "MISSING"
        return it
    it.market_ask, it.market_bid = ask, bid
    it.spread = round(ask - bid, 4) if bid is not None else None
    it.estimated_fee = fee_for(ask, it.fee_rate, it.fees_enabled)
    it.eligible = True
    return it
