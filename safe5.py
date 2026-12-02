"""safe5 - SAFE forward test with a simulated tap delay (Polymarket US BTC 5m). PAPER ONLY, LOG-ONLY.

Pre-registered in lab/safe/PREREG_DRAFT.md. Never places orders, needs no keys, sends no Discord tickets.

agent.py (frozen, unchanged) already decides SAFE at 3:00/2:00 left and appends the row to
data/checkpoints.csv. This watcher runs next to it in the same job: it sees each new SAFE row,
re-reads the live ask on that side at +5/10/20/30 s after it saw the row, and logs one line per
market to data/safe5_signals.csv. `grade` settles them from data/results.csv (written by grade.py)
and writes data/safe5_report.md.

  python safe5.py watch [seconds]   watch for new SAFE signals (default: RUN_MINUTES*60 + 90)
  python safe5.py grade             settle + report (no network)
"""
import csv
import math
import os
import sys
import time
from datetime import datetime, timezone

import requests

import agent

EXPERIMENT = "safe5-v1"
SIGNALS = os.path.join("data", "safe5_signals.csv")
REPORT = os.path.join("data", "safe5_report.md")
RESULTS = os.path.join("data", "results.csv")
CHECKS = agent.DATA
WINDOW = agent.WINDOW
DELAYS = (5, 10, 20, 30)
PRIMARY = 10                       # pre-registered simulated tap (seconds after the signal is seen)
PRICE_BAND = agent.SAFE_PRICE      # (0.55, 0.85): the fill must still be inside SAFE's own price band
LATE_TOL = agent.LATE_TOL          # a price check answered more than 3 s late is not trusted
STALE_SIGNAL_S = 10.0              # signal row seen more than 10 s after agent.py logged it: rejected, never a trade
FEE = 0.095                        # judged fee (Polymarket US, same as the 5m experiment)
FEE_SENS = 0.11                    # observed fee: sensitivity line only
SCREEN_N, TARGET_N = 100, 300
BLOCK_S = 4 * 3600                 # confidence intervals clustered by 4-hour block of round start (correlated rounds)
FIELDS = ["t_start", "slug", "secs_left", "side", "signal_price", "signal_ev", "model_up", "signal_logged_utc", "t_seen",
          "signal_lag_s", "signal_status", "mkt_found",
          *[f"ask_{d}" for d in DELAYS], *[f"ask_{d}_at" for d in DELAYS], *[f"size_{d}" for d in DELAYS],
          *[f"status_{d}" for d in DELAYS], *[f"ev_{d}" for d in DELAYS], "fill_price", "status", "winner", "result",
          *[f"pnl10_{d}" for d in DELAYS], "pnl10", "pnl10_fee011", "model_id", "agent_version", "experiment"]


# ---------- pure helpers (unit-tested) ----------

def fill_status(ask, at, delay, closed=False, band=PRICE_BAND, late_tol=LATE_TOL):
    """(fill price or None, status) for a tap `delay` s after the signal was seen. `at` = seconds after the
    signal when the quote ANSWER arrived, so a slow (stale) answer counts as late."""
    if closed or ask is None or at is None or at - delay > late_tol:
        return None, "UNCONFIRMED"
    if not band[0] <= ask <= band[1]:
        return None, "EXPIRED"
    return ask, "FILLABLE"


def pnl10(price, won, fee=FEE):
    """$10 at this price after the fee (same formula as agent.pnl_10)."""
    shares = 10 / price
    f = fee * price * (1 - price) * shares
    return round(shares * (1 - price) - f, 2) if won else round(-(10 + f), 2)


def breakeven(price, fee=FEE):
    return price + fee * price * (1 - price)


def edge_at(model_up, side, ask, fee=FEE):
    """Diagnostic only: the model's edge at the entry price. SAFE's 4c edge is checked at the SIGNAL by agent.py;
    it is NOT re-checked at entry (pre-registered), so this never filters a trade."""
    try:
        p = float(model_up) if side == "Up" else 1 - float(model_up)
        return round(p - ask - fee * ask * (1 - ask), 4)
    except (TypeError, ValueError):
        return None


def utc_ts(s):
    try:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
    except (TypeError, ValueError):
        return None


def signal_lag(logged_utc, t_seen):
    """Seconds between agent.py logging the row (second resolution, so up to ~1 s early) and safe5 seeing it."""
    t = utc_ts(logged_utc)
    return round(t_seen - t, 2) if t is not None else None


def new_safe_rows(lines, header, seen):
    """SAFE rows from freshly appended checkpoint lines, one per market (first qualifying checkpoint)."""
    out = []
    for r in csv.DictReader(lines, fieldnames=header):
        t0 = r.get("t_start")
        if r.get("safe_side") and t0 and t0 not in seen:
            seen.add(t0)
            out.append(r)
    return out


def official(rows):
    """Eligible trades (settled, filled at the primary delay), oldest round first. The verdict uses ONLY the
    first TARGET_N of these; later trades are reported separately and never change it."""
    tr = sorted((r for r in rows if r.get("result") in ("WIN", "LOSS")), key=lambda r: int(r["t_start"]))
    return tr[:TARGET_N], tr[TARGET_N:]


def stats(trades, key="pnl10", block_s=BLOCK_S):
    tr = [r for r in trades if r.get(key) not in ("", None)]
    if not tr:
        return None
    pn = [float(r[key]) for r in tr]
    n, mean = len(pn), sum(pn) / len(pn)
    sd = math.sqrt(sum((x - mean) ** 2 for x in pn) / (n - 1)) if n > 1 else 0.0
    iid = 1.96 * sd / math.sqrt(n) if n > 1 else float("inf")
    blocks = {}
    for r, x in zip(tr, pn):                               # cluster-robust SE: blocks of rounds, not single rounds
        b = blocks.setdefault(int(r["t_start"]) // block_s, [0.0, 0])
        b[0] += x; b[1] += 1
    g = len(blocks)
    if g > 1:
        var = sum((s - k * mean) ** 2 for s, k in blocks.values()) / n ** 2 * g / (g - 1)
        blk = 1.96 * math.sqrt(var)
    else:
        blk = float("inf")
    eq = peak = dd = 0.0
    for x in pn:
        eq += x; peak = max(peak, eq); dd = max(dd, peak - eq)
    return {"n": n, "wins": sum(r["result"] == "WIN" for r in tr), "pnl": round(sum(pn), 2), "mean": mean,
            "lo": mean - blk, "hi": mean + blk, "lo_iid": mean - iid, "hi_iid": mean + iid, "blocks": g, "dd": round(dd, 2)}


def verdict(s):
    if s is None or s["n"] < TARGET_N:
        return f"NOT JUDGED (need {TARGET_N} trades)"
    if s["pnl"] <= 0:
        return "FAIL"
    return "PASS" if s["lo"] > 0 else "INCONCLUSIVE"


# ---------- io ----------

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(rows):
    os.makedirs("data", exist_ok=True)
    with open(SIGNALS, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: int(r["t_start"])))


def append(row):
    rows = load(SIGNALS)
    if any(r["t_start"] == str(row["t_start"]) for r in rows):
        return
    save(rows + [row])


# ---------- watch ----------

def finish(w):
    row = {k: w.get(k, "") for k in FIELDS}
    row["signal_lag_s"] = "" if w.get("signal_lag_s") is None else w["signal_lag_s"]
    for d in DELAYS:
        ask, at, sz = w["asks"].get(d), w["at"].get(d), w["sizes"].get(d)
        px, st = fill_status(ask, at, d, closed=w["closed"].get(d, False))
        if w["signal_status"] != "OK":
            px, st = None, "REJECTED"
        row[f"ask_{d}"] = "" if ask is None else ask
        row[f"ask_{d}_at"] = "" if at is None else at
        row[f"size_{d}"] = "" if sz is None else sz
        row[f"status_{d}"] = st
        ev = edge_at(w.get("model_up"), w["side"], ask) if ask is not None else None
        row[f"ev_{d}"] = "" if ev is None else ev
        if d == PRIMARY:
            row["fill_price"], row["status"] = ("" if px is None else px), st
    append(row)
    print(f"  safe5 {w['slug']} {w['side']} signal {w['signal_price']} [{w['signal_status']}] -> +{PRIMARY}s {row['status']} {row['fill_price']}")


def start_watch(r, t_seen, session):
    """t_seen is taken BEFORE any network call, so the market lookup can't push the simulated tap later."""
    lag = signal_lag(r.get("logged_utc"), t_seen)
    w = {"t_start": r["t_start"], "slug": r["slug"], "secs_left": r["secs_left"], "side": r["safe_side"],
         "signal_price": r["safe_price"], "signal_ev": r["safe_ev"], "model_up": r.get("model_up"),
         "signal_logged_utc": r.get("logged_utc"), "t_seen": round(t_seen, 3), "signal_lag_s": lag,
         "signal_status": "OK" if lag is not None and lag <= STALE_SIGNAL_S else "STALE_SIGNAL",
         "asks": {}, "at": {}, "sizes": {}, "closed": {}, "model_id": r.get("model_id"),
         "agent_version": r.get("version"), "experiment": EXPERIMENT, "mkt": None}
    if w["signal_status"] == "OK":
        try:
            w["mkt"] = (agent.get_us_market(session, int(r["t_start"])) or {}).get("mkt")
        except Exception:
            w["mkt"] = None
    w["mkt_found"] = bool(w["mkt"])
    return w


def poll(w, session, now):
    due = [d for d in DELAYS if d not in w["asks"] and now >= w["t_seen"] + d]
    for d in due[:-1]:                                   # a stalled loop can't measure older slots now
        w["asks"][d], w["at"][d] = None, None
    for d in due[-1:]:
        closed = time.time() >= int(w["t_start"]) + WINDOW
        ask, sz = None, None
        if w["mkt"] and not closed and w["signal_status"] == "OK":
            try:
                ask, sz = agent.side_quote(session, w["mkt"], w["side"])
            except Exception:
                ask, sz = None, None
        t_ans = time.time()                               # when the answer ARRIVED
        w["asks"][d], w["at"][d], w["sizes"][d] = ask, round(t_ans - w["t_seen"], 2), sz
        w["closed"][d] = closed or t_ans >= int(w["t_start"]) + WINDOW


def watch(seconds):
    print(f"safe5 {EXPERIMENT} | paper only, log-only | watching {seconds:.0f}s | primary tap +{PRIMARY}s")
    session = requests.Session()
    seen = {r["t_start"] for r in load(SIGNALS)}
    offset, header, buf = None, None, ""
    watchers = []
    stop = time.time() + seconds
    while time.time() < stop or watchers:
        if time.time() > stop + 60:                          # never hang past the job
            break
        if os.path.exists(CHECKS):
            size = os.path.getsize(CHECKS)
            with open(CHECKS, "rb") as f:
                header = next(csv.reader([f.readline().decode("utf-8")]))
                if offset is None or size < offset:          # start (or file rewritten): only rows written from now on
                    offset = size
                f.seek(offset)
                raw = f.read()
            if raw:
                offset += len(raw)
                buf += raw.decode("utf-8", errors="replace")
                done, _, buf = buf.rpartition("\n")          # only complete lines
                if done and time.time() < stop:
                    for r in new_safe_rows((done + "\n").splitlines(), header, seen):
                        t_seen = time.time()
                        watchers.append(start_watch(r, t_seen, session))
                        print(f"  safe5 signal {r['slug']} {r['safe_side']} @ {r['safe_price']} ({r['secs_left']}s left)")
        now = time.time()
        for w in list(watchers):
            poll(w, session, now)
            if len(w["asks"]) == len(DELAYS) or now > w["t_seen"] + DELAYS[-1] + 30:
                finish(w)
                watchers.remove(w)
        time.sleep(0.5)
    print("safe5 done")


# ---------- grade + report ----------

def grade():
    rows = load(SIGNALS)
    res = {r["slug"]: r.get("winner") for r in load(RESULTS) if r.get("winner") in ("Up", "Down")}
    for r in rows:
        win = res.get(r["slug"])
        if not win or r.get("winner"):
            continue
        r["winner"] = win
        won = r["side"] == win
        for d in DELAYS:                                   # every delay graded on its own, whatever the primary did
            if r.get(f"status_{d}") == "FILLABLE":
                r[f"pnl10_{d}"] = pnl10(float(r[f"ask_{d}"]), won)
        if r.get("status") == "FILLABLE":
            r["result"] = "WIN" if won else "LOSS"
            r["pnl10"] = pnl10(float(r["fill_price"]), won)
            r["pnl10_fee011"] = pnl10(float(r["fill_price"]), won, FEE_SENS)
        else:
            r["result"] = "NO_TRADE"
    if rows:
        save(rows)
    report(rows)


def report(rows):
    off, extra = official(rows)
    s, s11 = stats(off), stats(off, "pnl10_fee011")
    settled = [r for r in rows if r.get("winner") and r.get("signal_status") == "OK"]
    be = [breakeven(float(r["fill_price"])) for r in off]
    n = len(off)
    L = ["# SAFE forward test (safe5)", "",
         f"Updated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}. PAPER ONLY, log-only, no tickets. "
         "Rules frozen in lab/safe/PREREG_DRAFT.md.", "",
         f"**Verdict: {verdict(s)}.** Screening look {min(n, SCREEN_N)}/{SCREEN_N} (no verdict) · research target {n}/{TARGET_N}. "
         f"The verdict uses only the first {TARGET_N} trades in time order.", "",
         f"- Signals seen: {len(rows)} · settled: {len(settled)} · **trades at +{PRIMARY}s: {n}** · "
         f"no trade (moved out of the 55-85c band or unconfirmed): {sum(r.get('result') == 'NO_TRADE' for r in settled)}"]
    if s:
        L += [f"- Win rate **{s['wins'] / s['n']:.1%}** vs break-even {sum(be) / len(be):.1%} (price paid + fee)",
              f"- **P&L after fees {s['pnl']:+.2f}** at $10 a trade · per settled signal {s['pnl'] / max(len(settled), 1):+.2f} "
              f"(no-trades count as $0)",
              f"- 95% range per trade, clustered by 4-hour block ({s['blocks']} blocks, used for the verdict): "
              f"{s['lo']:+.2f} to {s['hi']:+.2f} · simple (diagnostic): {s['lo_iid']:+.2f} to {s['hi_iid']:+.2f}",
              f"- Max drawdown -{s['dd']:.2f}" + (f" · fee 0.11 sensitivity (not judged): {s11['pnl']:+.2f}" if s11 else "")]
    if extra:
        x = stats(extra)
        L.append(f"- After the {TARGET_N}-trade target (reported, never changes the verdict): {x['n']} trades, P&L {x['pnl']:+.2f}")
    L += ["", "## Every delay graded on its own (diagnostic; the primary stays +10s)", "",
          "| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |", "|---|---|---|---|---|"]
    for d in DELAYS:
        ok = sum(r.get(f"status_{d}") == "FILLABLE" for r in rows)
        pn = [float(r[f"pnl10_{d}"]) for r in rows if r.get(f"pnl10_{d}") not in ("", None)]
        un = sum(r.get(f"status_{d}") == "UNCONFIRMED" for r in rows)
        L.append(f"| +{d}s{' (primary)' if d == PRIMARY else ''} | {ok}/{len(rows)} | {len(pn)} | {sum(pn):+.2f} | {un} |")
    for cp in ("180", "120"):
        sc = stats([r for r in off if r.get("secs_left") == cp])
        if sc:
            L.append(f"- {int(cp) // 60}:00 left: {sc['n']} trades, win {sc['wins'] / sc['n']:.0%}, P&L {sc['pnl']:+.2f}")
    lags = sorted(float(r["signal_lag_s"]) for r in rows if r.get("signal_lag_s") not in ("", None))
    evs = [float(r[f"ev_{PRIMARY}"]) for r in off if r.get(f"ev_{PRIMARY}") not in ("", None)]
    L += ["", "## Data health", "",
          f"- Stale signals rejected (seen >{STALE_SIGNAL_S:.0f}s after logging): {sum(r.get('signal_status') == 'STALE_SIGNAL' for r in rows)}"
          f" · signal lag median {lags[len(lags) // 2] if lags else 'n/a'}s, max {lags[-1] if lags else 'n/a'}s",
          f"- Market lookup failed: {sum(r.get('mkt_found') == 'False' for r in rows)} · duplicate markets: "
          f"{len(rows) - len({r['t_start'] for r in rows})}",
          f"- Model edge at the +{PRIMARY}s entry price (diagnostic only; the 4c edge rule applies at the signal): "
          + (f"median {sorted(evs)[len(evs) // 2]:+.3f}, below 0 on {sum(e < 0 for e in evs)}/{len(evs)}" if evs else "n/a"),
          "- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified."]
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "watch":
        secs = float(sys.argv[2]) if len(sys.argv) > 2 else float(os.getenv("RUN_MINUTES", "55")) * 60 + 90
        watch(secs)
    elif cmd == "grade":
        grade()
    else:
        print(__doc__)
