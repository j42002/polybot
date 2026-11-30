"""Digital twin: rebuild Strategy #1 decisions from recorded raw observations, offline.

Input: JSONL, one observation per line (append-only raw data; nothing here fetches anything):
  {"type": "market", "market_id", "round_start", "price_to_beat", "fee_rate", "fees_enabled", "condition_id", "token_ids", "recv_ts"}
  {"type": "quote",  "market_id", "seq", "src_ts", "recv_ts", "source": "ws"|"rest", "bid_up", "ask_up", "bid_down", "ask_down", "depth"?}
  {"type": "btc",    "source", "src_ts", "recv_ts", "price"}
  {"type": "settlement", "market_id", "winner", "recv_ts"}
Rules
- Only observations with recv_ts <= decision time are visible (no look-ahead).
- Duplicates (same market_id+seq) are dropped; out-of-order arrivals are applied by src_ts, newest wins.
- Quotes older than MAX_QUOTE_AGE_MS at decision time are STALE (never silently used).
- Depth that was never recorded stays DEPTH_UNKNOWN.
- Same input + same code -> byte-identical output (canonical JSON, sorted).
"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def load(lines):
    obs = []
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        try:
            obs.append(json.loads(ln))
        except json.JSONDecodeError:
            obs.append({"type": "malformed"})
    return obs


def snapshot(obs, market, t):
    """Decision-time state for one market from observations received at or before t."""
    seen, quote = set(), None
    for o in sorted((o for o in obs if o.get("type") == "quote" and o.get("market_id") == market["market_id"]
                     and o.get("recv_ts", 1e18) <= t), key=lambda o: (o.get("src_ts", 0), o.get("seq", 0))):
        key = (o["market_id"], o.get("seq"))
        if key in seen:
            continue
        seen.add(key)
        quote = o
    btc = sorted((o for o in obs if o.get("type") == "btc" and o.get("recv_ts", 1e18) <= t), key=lambda o: o["src_ts"])
    at = lambda ts: next((b["price"] for b in reversed(btc) if b["src_ts"] <= ts), None)
    rs = market["round_start"]
    snap = {"market_id": market["market_id"], "round_start": rs, "observed_at": t,
            "price_to_beat": market.get("price_to_beat"), "fee_rate": market.get("fee_rate"),
            "fees_enabled": market.get("fees_enabled"), "condition_id": market.get("condition_id", ""),
            "token_ids": market.get("token_ids") or [],
            "btc_t": at(t), "btc_t_60": at(t - 60),
            "btc_path": [p for p in (at(rs + 60 * k) for k in range(1, 13)) if p is not None]}
    if quote:
        snap["quote"] = {k: quote.get(k) for k in ("bid_up", "ask_up", "bid_down", "ask_down")}
        snap["quote"]["age_ms"] = round((t - quote["src_ts"]) * 1000, 1)
        snap["quote_source"] = quote.get("source", "")
        if quote.get("bid_up") is not None and quote.get("ask_up") is not None:
            snap["up_mid"] = round((quote["bid_up"] + quote["ask_up"]) / 2, 4)
        if quote.get("depth") is not None:
            snap["depth"] = quote["depth"]
    return snap


def replay(lines, rule=None, judged=True, decision_offset=h.DECISION_S):
    obs = load(lines)
    markets = {}
    for o in obs:
        if o.get("type") == "market" and o.get("market_id") and o.get("round_start") is not None:
            markets.setdefault(o["market_id"], o)          # first metadata record wins (append-only)
    out = []
    for mid in sorted(markets):
        m = markets[mid]
        out.append(h.decide(snapshot(obs, m, m["round_start"] + decision_offset), rule=rule, judged=judged))
    return out


def outcomes(lines):
    return {o["market_id"]: o for o in load(lines) if o.get("type") == "settlement"}


def run(lines, **kw):
    """Canonical bytes: same input + same code -> same output."""
    body = "\n".join(i.to_json() for i in replay(lines, **kw))
    digest = hashlib.sha256("\n".join(l.strip() for l in lines if l.strip()).encode()).hexdigest()[:16]
    return json.dumps({"input_sha": digest, "harness": h.STRATEGY_VERSION}, sort_keys=True) + "\n" + body + "\n"


if __name__ == "__main__":
    path = sys.argv[1]
    rule = sys.argv[2] if len(sys.argv) > 2 else None
    sys.stdout.write(run(open(path, encoding="utf-8").readlines(), rule=rule, judged=rule is None))
