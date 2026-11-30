"""Fee sensitivity for the judged 5m paper cohort. Reporting only: never feeds back into grading.

Recomputes the SAME simulated trades (grade.py research cohort: v18+ tickets with WIN/LOSS)
under separate assumptions. Each line is its own number; they are never merged.
  A  judged      0.095 (the frozen coefficient; must reproduce data/report.md exactly)
  B  observed    0.11  (live feeCoefficient read by Mirror since 2026-11-28)
  C  zero fee
  D  stress      observed fee + 1c worse entry price

  python lab/fees/fee_sensitivity.py           print + write lab/fees/SENSITIVITY.md
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import fee_registry as fr  # noqa: E402

TICKETS = os.path.join(ROOT, "data", "tickets.csv")
OUT = os.path.join(HERE, "SENSITIVITY.md")
EXP_MIN = 18   # same cohort rule as grade.py:49


def cohort(rows):
    def ver(r):
        try:
            return int(str(r.get("version", "")).rsplit("v", 1)[-1])
        except ValueError:
            return 0
    return [r for r in rows if ver(r) >= EXP_MIN and r.get("result") in ("WIN", "LOSS") and r.get("fill_price")]


def stats(pnls):
    n = len(pnls)
    if not n:
        return {"n": 0}
    m = sum(pnls) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in pnls) / (n - 1)) if n > 1 else 0.0
    h = 1.96 * sd / math.sqrt(n) if n > 1 else 0.0
    return {"n": n, "total": round(sum(pnls), 2), "per_trade": round(m, 2), "lo": round(m - h, 2), "hi": round(m + h, 2)}


def scenarios(trades, observed=0.11):
    judged = fr.record(fr.FROZEN["5m paper tickets v18+"])["coefficient"]
    sc = [("A", f"judged coefficient {judged} (official)", judged, 0.0),
          ("B", f"observed live coefficient {observed} (sensitivity)", observed, 0.0),
          ("C", "zero fee (sensitivity)", 0.0, 0.0),
          ("D", f"observed {observed} + 1c worse entry (stress)", observed, 0.01)]
    out = []
    for key, label, coef, fric in sc:
        p = [fr.pnl_10(float(t["fill_price"]), t["result"] == "WIN", coef, fric) for t in trades]
        be = [min(float(t["fill_price"]) + fric, 0.99) + fr.fee_per_share(min(float(t["fill_price"]) + fric, 0.99), coef) for t in trades]
        out.append({"key": key, "label": label, "coef": coef, "friction": fric, **stats(p),
                    "breakeven": round(sum(be) / len(be), 4) if be else None})
    return out


def report(trades, sc, logged_total):
    wins = sum(t["result"] == "WIN" for t in trades)
    L = ["# Fee sensitivity: 5m paper cohort (v18+)", "",
         "Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.", "",
         f"Trades: {len(trades)} · wins {wins} ({wins / len(trades):.0%})" if trades else "Trades: 0", "",
         "| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |", "|---|---|---|---|---|---|"]
    for s in sc:
        if s["n"]:
            L.append(f"| {s['key']} | {s['label']} | {s['total']:+.2f} | {s['per_trade']:+.2f} | {s['lo']:+.2f} to {s['hi']:+.2f} | {s['breakeven']:.1%} |")
    L += ["", f"Check: line A reproduces the logged pnl10 total ({logged_total:+.2f}): "
          f"{'YES' if sc and abs(sc[0].get('total', 0) - logged_total) < 0.011 else 'NO - investigate'}.",
          "Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known."]
    return "\n".join(L) + "\n"


def main():
    with open(TICKETS, newline="", encoding="utf-8") as f:
        trades = cohort(list(csv.DictReader(f)))
    logged = round(sum(float(t.get("pnl10") or 0) for t in trades), 2)
    sc = scenarios(trades)
    txt = report(trades, sc, logged)
    open(OUT, "w", encoding="utf-8").write(txt)
    print(txt)
    return sc, logged


if __name__ == "__main__":
    main()
