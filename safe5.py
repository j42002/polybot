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
DELAYS = (5, 10, 20, 30)
PRIMARY = 10                       # pre-registered simulated tap (seconds after the signal is seen)
PRICE_BAND = agent.SAFE_PRICE      # (0.55, 0.85): the fill must still be inside SAFE's own price band
LATE_TOL = agent.LATE_TOL          # a price check more than 3 s late is not trusted
FEE = 0.095                        # judged fee (Polymarket US, same as the 5m experiment)
FEE_SENS = 0.11                    # observed fee: sensitivity line only
SCREEN_N, TARGET_N = 100, 300
FIELDS = ["t_start", "slug", "secs_left", "side", "signal_price", "signal_ev", "signal_logged_utc", "t_seen",
          *[f"ask_{d}" for d in DELAYS], *[f"ask_{d}_at" for d in DELAYS], *[f"size_{d}" for d in DELAYS],
          *[f"status_{d}" for d in DELAYS], "fill_price", "status", "winner", "result",
          *[f"pnl10_{d}" for d in DELAYS], "pnl10", "pnl10_fee011", "model_id", "agent_version", "experiment"]


# ---------- pure helpers (unit-tested) ----------

def fill_status(ask, at, delay, band=PRICE_BAND, late_tol=LATE_TOL):
    """(fill price or None, status) for a tap `delay` s after the signal."""
    if ask is None or at is None or at - delay > late_tol:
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


def new_safe_rows(lines, header, seen):
    """SAFE rows from freshly appended checkpoint lines, one per market (first qualifying checkpoint)."""
    out = []
    for r in csv.DictReader(lines, fieldnames=header):
        t0 = r.get("t_start")
        if r.get("safe_side") and t0 and t0 not in seen:
            seen.add(t0)
            out.append(r)
    return out


def summary(rows, key="pnl10"):
    tr = [r for r in rows if r.get("result") in ("WIN", "LOSS") and r.get(key) not in ("", None)]
    if not tr:
        return None
    pn = [float(r[key]) for r in tr]
    n, mean = len(pn), sum(pn) / len(pn)
    sd = math.sqrt(sum((x - mean) ** 2 for x in pn) / (n - 1)) if n > 1 else 0.0
    half = 1.96 * sd / math.sqrt(n) if n > 1 else float("inf")
    eq = peak = dd = 0.0
    for x in pn:
        eq += x; peak = max(peak, eq); dd = max(dd, peak - eq)
    return {"n": n, "wins": sum(r["result"] == "WIN" for r in tr), "pnl": round(sum(pn), 2), "mean": mean,
            "lo": mean - half, "hi": mean + half, "dd": round(dd, 2)}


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
    for d in DELAYS:
        px, st = fill_status(w["asks"].get(d), w["at"].get(d), d)
        row[f"ask_{d}"], row[f"ask_{d}_at"], row[f"size_{d}"] = (w["asks"].get(d) if w["asks"].get(d) is not None else "",
                                                                 w["at"].get(d) if w["at"].get(d) is not None else "",
                                                                 w["sizes"].get(d) if w["sizes"].get(d) is not None else "")
        row[f"status_{d}"] = st
        if d == PRIMARY:
            row["fill_price"], row["status"] = (px if px is not None else ""), st
    append(row)
    print(f"  safe5 {w['slug']} {w['side']} signal {w['signal_price']} -> +{PRIMARY}s {row['status']} {row['fill_price']}")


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
                        try:
                            mkt = (agent.get_us_market(session, int(r["t_start"])) or {}).get("mkt")
                        except Exception:
                            mkt = None
                        watchers.append({"t_start": r["t_start"], "slug": r["slug"], "secs_left": r["secs_left"],
                                         "side": r["safe_side"], "signal_price": r["safe_price"], "signal_ev": r["safe_ev"],
                                         "signal_logged_utc": r["logged_utc"], "t_seen": round(time.time(), 3),
                                         "mkt": mkt, "asks": {}, "at": {}, "sizes": {}, "model_id": r.get("model_id"),
                                         "agent_version": r.get("version"), "experiment": EXPERIMENT})
                        print(f"  safe5 signal {r['slug']} {r['safe_side']} @ {r['safe_price']} ({r['secs_left']}s left)")
        now = time.time()
        for w in list(watchers):
            due = [d for d in DELAYS if d not in w["asks"] and now >= w["t_seen"] + d]
            for d in due[:-1]:                               # a stalled loop can't measure older slots now
                w["asks"][d], w["at"][d] = None, None
            for d in due[-1:]:
                try:
                    ask, sz = agent.side_quote(session, w["mkt"], w["side"]) if w["mkt"] else (None, None)
                except Exception:
                    ask, sz = None, None
                w["asks"][d], w["at"][d], w["sizes"][d] = ask, round(time.time() - w["t_seen"], 2), sz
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
        if not win or r.get("result"):
            continue
        r["winner"] = win
        if r.get("status") != "FILLABLE":
            r["result"] = "NO_TRADE"
            continue
        won = r["side"] == win
        r["result"] = "WIN" if won else "LOSS"
        r["pnl10"] = pnl10(float(r["fill_price"]), won)
        r["pnl10_fee011"] = pnl10(float(r["fill_price"]), won, FEE_SENS)
        for d in DELAYS:
            if r.get(f"status_{d}") == "FILLABLE":
                r[f"pnl10_{d}"] = pnl10(float(r[f"ask_{d}"]), won)
    if rows:
        save(rows)
    report(rows)


def report(rows):
    s, s11 = summary(rows), summary(rows, "pnl10_fee011")
    settled = [r for r in rows if r.get("result")]
    tr = [r for r in rows if r.get("result") in ("WIN", "LOSS")]
    be = [breakeven(float(r["fill_price"])) for r in tr]
    L = ["# SAFE forward test (safe5)", "",
         f"Updated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}. PAPER ONLY, log-only, no tickets. "
         "Rules frozen in lab/safe/PREREG_DRAFT.md.", "",
         f"**Verdict: {verdict(s)}.** Screening look {s['n'] if s else 0}/{SCREEN_N} (no verdict) · research target "
         f"{s['n'] if s else 0}/{TARGET_N}.", "",
         f"- Signals seen: {len(rows)} · settled: {len(settled)} · **trades at +{PRIMARY}s: {len(tr)}** · "
         f"no trade (moved out of the 55-85c band or unconfirmed): {sum(r.get('result') == 'NO_TRADE' for r in rows)}"]
    if s:
        L += [f"- Win rate **{s['wins'] / s['n']:.1%}** vs break-even {sum(be) / len(be):.1%} (price paid + fee)",
              f"- **P&L after fees {s['pnl']:+.2f}** at $10 a trade · 95% range per trade {s['lo']:+.2f} to {s['hi']:+.2f} "
              f"· max drawdown -{s['dd']:.2f}",
              f"- Fee sensitivity (0.11, not judged): {s11['pnl']:+.2f}" if s11 else ""]
    L += ["", "| Simulated tap | Still buyable | Trades settled | P&L ($10 each) |", "|---|---|---|---|"]
    for d in DELAYS:
        ok = sum(r.get(f"status_{d}") == "FILLABLE" for r in rows)
        pn = [float(r[f"pnl10_{d}"]) for r in rows if r.get(f"pnl10_{d}") not in ("", None)]
        L.append(f"| +{d}s{' (primary)' if d == PRIMARY else ''} | {ok}/{len(rows)} | {len(pn)} | {sum(pn):+.2f} |")
    for cp in ("180", "120"):
        sc = summary([r for r in rows if r.get("secs_left") == cp])
        if sc:
            L.append(f"- {int(cp) // 60}:00 left: {sc['n']} trades, win {sc['wins'] / sc['n']:.0%}, P&L {sc['pnl']:+.2f}")
    L += ["", "Simulated quote availability, not verified fills: ask size is logged but its units are not verified."]
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(x for x in L if x is not None) + "\n")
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
