"""Strategy #1 harness + digital twin + report. Synthetic data only; nothing is collected."""
import dataclasses
import json
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "lab", "strategy12"), os.path.join(ROOT, "lab", "fees")]
import harness as h  # noqa: E402
import replay as rp  # noqa: E402
import report as rep  # noqa: E402

RS = 1796000400   # a round start (UTC seconds)
T = RS + 720


def market(mid="M1", rs=RS, ptb=60000.0, fee=0.11, enabled=True):
    return {"type": "market", "market_id": mid, "round_start": rs, "price_to_beat": ptb, "fee_rate": fee,
            "fees_enabled": enabled, "recv_ts": rs}


def quote(mid="M1", seq=1, src=T - 1, recv=T - 0.5, ask_up=0.80, bid_up=0.78, source="ws", **kw):
    return {"type": "quote", "market_id": mid, "seq": seq, "src_ts": src, "recv_ts": recv, "source": source,
            "ask_up": ask_up, "bid_up": bid_up, "ask_down": round(1 - bid_up, 2), "bid_down": round(1 - ask_up, 2), **kw}


def btc(ts, price, recv=None):
    return {"type": "btc", "source": "coinbase", "src_ts": ts, "recv_ts": recv if recv is not None else ts + 0.2, "price": price}


def lines(*objs):
    return [json.dumps(o) for o in objs]


def path(up=True):
    step = 5 if up else -5
    return [btc(RS + 60 * k, 60000 + step * k) for k in range(0, 13)]


def one(objs, rule="T1_LEAN", judged=False, offset=720):
    return rp.replay(lines(*objs), rule=rule, judged=judged, decision_offset=offset)[0]


# ---- owner gate ----
def test_judged_path_refuses_until_trend_definition_approved():
    assert h.TREND_DEFINITION == "PENDING_OWNER_APPROVAL" and h.LIVE_EXECUTION is False
    it = one([market(), quote(), *path()], judged=True)
    assert it.side == "" and not it.eligible and it.skip_reason == "trend_definition_pending"


# ---- timing ----
def test_exact_timestamp_and_tolerance_edges():
    base = [market(), *path()]
    for off, ok in ((720, True), (710, True), (730, True), (709.9, False), (730.1, False)):
        q = quote(src=RS + off - 1, recv=RS + off - 0.5)
        it = one(base + [q], offset=off)
        assert (it.skip_reason != "outside_decision_tolerance") == ok, (off, it.skip_reason)


# ---- direction ----
def test_up_and_down():
    assert one([market(), quote(), *path(True)]).side == "Up"
    it = one([market(), quote(ask_up=0.22, bid_up=0.20), *path(False)])
    assert it.side == "Down" and it.market_ask == 0.8 and it.eligible


def test_no_trend_and_missing_input():
    flat = [btc(RS + 60 * k, 60000) for k in range(13)]
    assert one([market(), quote(), *flat], rule="T2_MOMENTUM60").skip_reason == "no_trend"
    assert one([market(), quote()], rule="T1_LEAN").skip_reason == "missing_trend_input"


# ---- quotes and fees ----
def test_no_quote_and_stale_quote():
    assert one([market(), *path()]).skip_reason == "no_quote"
    it = one([market(), quote(src=T - 30, recv=T - 29), *path()])
    assert it.skip_reason == "stale_quote" and it.data_health == "STALE" and not it.eligible


def test_fee_enabled_and_disabled():
    on = one([market(fee=0.11), quote(), *path()])
    off = one([market(enabled=False), quote(), *path()])
    assert abs(on.estimated_fee - 0.11 * 0.8 * 0.2) < 1e-9 and off.estimated_fee == 0.0


# ---- digital twin data handling ----
def test_late_data_cannot_enter():
    late = quote(seq=9, src=T - 0.2, recv=T + 2, ask_up=0.95, bid_up=0.94)     # arrived after the decision
    it = one([market(), quote(), late, *path()])
    assert it.market_ask == 0.80
    late_btc = [btc(RS + 60 * k, 60000 + 5 * k) for k in range(12)] + [btc(T, 50000, recv=T + 5)]
    assert one([market(), quote(), *late_btc]).signal_inputs["btc_t"] != 50000


def test_duplicates_out_of_order_and_rest_fallback():
    newer = quote(seq=2, src=T - 0.8, recv=T - 0.7, ask_up=0.82, bid_up=0.80, source="rest")
    older_arrives_last = quote(seq=1, src=T - 3, recv=T - 0.1, ask_up=0.70, bid_up=0.68)
    dup = quote(seq=2, src=T - 0.8, recv=T - 0.6, ask_up=0.99, bid_up=0.98, source="rest")
    it = one([market(), newer, older_arrives_last, dup, *path()])
    assert it.market_ask == 0.82 and it.quote_source == "rest"


def test_market_rollover_and_depth_unknown():
    other = quote(mid="M2", ask_up=0.55, bid_up=0.53)
    it = one([market(), quote(), other, *path()])
    assert it.market_ask == 0.80 and it.visible_depth == "DEPTH_UNKNOWN"
    assert one([market(), quote(depth={"ask_up": 120}), *path()]).visible_depth == {"ask_up": 120}


def test_malformed_lines_and_byte_stability():
    objs = [market(), quote(), *path()]
    ls = lines(*objs) + ["{not json", ""]
    a = rp.run(ls, rule="T1_LEAN", judged=False)
    assert a == rp.run(ls, rule="T1_LEAN", judged=False)
    shuffled = ls[:]
    random.Random(7).shuffle(shuffled)
    assert a.split("\n", 1)[1] == rp.run(shuffled, rule="T1_LEAN", judged=False).split("\n", 1)[1]


def test_schema_matches_intent():
    schema = json.load(open(os.path.join(ROOT, "lab", "strategy12", "schema.json")))
    assert set(schema["required"]) == {f.name for f in dataclasses.fields(h.PredictionIntent)}


# ---- report ----
def _intent(mid, ask, side="Up", rs=RS):
    it = h.PredictionIntent(h.EXPERIMENT_ID, h.STRATEGY_VERSION, mid, rs + 720, rs, rs + 900, 720, 180, "T1_LEAN",
                            side=side, market_ask=ask, market_bid=ask - 0.02, spread=0.02, fees_enabled=True,
                            fee_rate=0.11, estimated_fee=0.11 * ask * (1 - ask), eligible=True)
    return it


def test_report_counts_keep_missing_rows_and_reject_impossible_outcomes():
    its = [_intent("A", 0.9), _intent("B", 0.9), _intent("C", 0.9)]
    skip = h.PredictionIntent(h.EXPERIMENT_ID, h.STRATEGY_VERSION, "D", T, RS, RS + 900, 720, 180, "T1_LEAN", skip_reason="no_quote")
    outs = {"A": {"winner": "Up", "recv_ts": RS + 901}, "B": {"winner": "Up", "recv_ts": RS + 100}}   # B resolved before prediction
    r = rep.evaluate(its + [skip], outs)
    assert r["rounds_seen"] == 4 and r["missing_quote"] == 1 and r["unresolved"] == 1
    assert r["invalid_outcome_before_prediction"] == 1 and r["wins"] == 1 and r["missingness"] == 0.25


def test_high_win_rate_can_lose_money():
    its = [_intent(f"M{i}", 0.95, rs=RS + 900 * i) for i in range(10)]
    outs = {f"M{i}": {"winner": "Up" if i < 9 else "Down", "recv_ts": RS + 900 * i + 901} for i in range(10)}
    r = rep.evaluate(its, outs)
    assert r["raw_win_rate"] == 0.9 and r["pnl_after_fee"] < 0 and r["avg_breakeven"] > 0.9
    fs = r["fee_sensitivity"]
    assert fs["B_zero_fee"] > fs["D_historical_0095"] > fs["A_recorded_fee"] > fs["C_recorded_fee_plus_1c"]
