"""Canonical system status + Claude resume packet + one-time milestones. Deterministic, read-only on research data.

Writes
  data/system/status.json        the single machine-readable truth (CyberHQ, vault, Discord, T-Embed read this)
  data/system/milestones.json    which milestones were already announced (each announced once)
  data/system/incidents.jsonl    self-healing journal (here: stale-data detection only; never changes strategy)
  lab/claude/STATE.json          short machine state for a resuming Claude session
  lab/claude/CONTEXT_PACKET.md   one page: read this + PROJECT_INSTRUCTIONS.md + BACKLOG.json, not the whole repo

  python lab/status_build.py           build files (no network)
  python lab/status_build.py --post    also post NEW milestone notices to the research channel (once each)
"""
import csv
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
SYS = P("data", "system")
FRESH_LIMIT_H = {"5m tickets": ("data/tickets.csv", "t_start", 8),   # maker15 + mirror15 stopped 2026-12-02: no longer collecting
                 "SAFE signals": ("data/safe5_signals.csv", "t_seen", 8)}
MAKER_STOPPED = "2026-12-02"


def read(path, default=""):
    try:
        return open(P(path), encoding="utf-8").read()
    except OSError:
        return default


def jread(path, default=None):
    try:
        return json.load(open(P(path), encoding="utf-8"))
    except (OSError, ValueError):
        return default


def rows(path):
    try:
        with open(P(path), newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except OSError:
        return []


def num(pat, text, cast=float, group=1):
    m = re.search(pat, text)
    return cast(m.group(group)) if m else None


def sha():
    s = os.getenv("GITHUB_SHA")
    if s:
        return s
    try:
        return subprocess.check_output(["git", "-C", ROOT, "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "unknown"


def five_min(report):
    return {"trades": num(r"screening milestone (\d+)/100", report, int), "screening_target": 100, "research_target": 300,
            "pnl_after_fees": num(r"Simulated profit after fees:\*\* ([+-]\d+(?:\.\d+)?)", report),
            "win_rate": num(r"win rate (\d+)% vs break-even", report, int),
            "breakeven": num(r"vs break-even (\d+)%", report, int),
            "ci95_per_trade": [num(r"95% range per trade ([+-]\d+(?:\.\d+)?) to", report), num(r"95% range per trade [+-]\d+(?:\.\d+)? to ([+-]\d+(?:\.\d+)?)", report)],
            "max_drawdown": num(r"Max drawdown:\*\* (-?\d+(?:\.\d+)?)", report),
            "expired_alerts": num(r"Expired alerts: (\d+)", report, int),
            "fee_judged": 0.095, "version_rule": "v18+ frozen (agent.py MODEL_FROZEN)",
            "verdict_rule": "nothing judged before 300 settled simulated trades; 100 is a screening look"}


def maker(report):
    return {"fills": num(r"filled (\d+)\*\*", report, int), "posted": num(r"Orders posted (\d+)", report, int), "milestone": 100,
            "verdict": num(r"\*\*Verdict: (\w+)\.\*\*", report, str),
            "first100": {"win": num(r"First 100 fills: win (\d+(?:\.\d+)?)%", report), "breakeven": num(r"vs break-even (\d+(?:\.\d+)?)% \(", report),
                         "pnl": num(r"First 100 fills:.*?P&L after fees ([+-]\d+(?:\.\d+)?)", report)},
            "pnl_after_fees_all": num(r"P&L after fees \*\*([+-]\d+(?:\.\d+)?)\*\*", report),
            "no_quote_or_data": num(r"no quote or data (\d+)", report, int),
            "verdict_rule": "first 100 fills: win rate must beat break-even by +3 points (data/maker15/PREREG.md)",
            "state": "STOPPED", "stopped": MAKER_STOPPED, "stop_note": "data/maker15/STOPPED.md"}


def safe5(report):
    return {"experiment": "safe5-v1", "state": "COLLECTING" if report else "NOT_STARTED", "prereg": "lab/safe/PREREG_DRAFT.md",
            "trades": num(r"trades at \+10s: (\d+)", report, int) or 0, "screening_target": 100, "research_target": 300,
            "pnl_after_fees": num(r"P&L after fees ([+-]\d+(?:\.\d+)?)\*\*", report),
            "verdict": num(r"\*\*Verdict: (.+?)\.\*\*", report, str)}


def freshness(now):
    out = {}
    for name, (path, col, limit) in FRESH_LIMIT_H.items():
        vals = [float(r[col]) for r in rows(path) if (r.get(col) or "").replace(".", "", 1).isdigit()]
        age = (now - max(vals)) / 3600 if vals else None
        out[name] = {"latest_age_h": round(age, 2) if age is not None else None, "limit_h": limit,
                     "state": "OK" if age is not None and age <= limit else "STALE" if os.path.exists(P(path)) else "NOT_STARTED"}
    return out


def gemini_state():
    log = [l for l in read("data/gemini_log.jsonl").splitlines() if l.strip()]
    verdicts = {}
    for r in rows("data/tickets.csv"):
        v = r.get("ai_verdict")
        if v:
            verdicts[v] = verdicts.get(v, 0) + 1
    if not log and not verdicts:
        return {"state": "NO_KEY", "detail": "GEMINI_API_KEY secret is empty in the 5m run (run 46506067106); no requests made",
                "opinions": 0}
    return {"state": "ACTIVE", "requests_logged": len(log), "verdicts": verdicts}


def agents():
    a = jread("lab/agents/status.json", {}) or {}
    lst = a.get("agents", [])
    return {"total": len(lst), "green": sum(x["status"] == "implemented" for x in lst),
            "by_agent": {x["name"]: x["emoji"] for x in lst}, "generated": a.get("generated")}


def tests_state():
    t = read("lab/checks/pytest.txt")
    m = re.search(r"(\d+) passed(?:, (\d+) failed)?", t) or re.search(r"(\d+) failed", t)
    if not t:
        return {"state": "NOT_RUN"}
    passed = num(r"(\d+) passed", t, int) or 0
    failed = num(r"(\d+) failed", t, int) or 0
    return {"state": "PASS" if failed == 0 and passed else "FAIL", "passed": passed, "failed": failed}


def strategy1():
    h = read("lab/strategy12/harness.py")
    td = num(r'TREND_DEFINITION = "([A-Z0-9_]+)"', h, str)
    reg = {x["id"]: x for x in (jread("lab/EXPERIMENTS.json", {}) or {}).get("experiments", [])}
    paused = reg.get("S1-BTC15M-12MIN", {}).get("status") == "PAUSED"
    return {"id": "S1-BTC15M-12MIN", "trend_definition": td,
            "state": "PAUSED_BY_OWNER" if paused else "AWAITING_OWNER_TREND_DEFINITION" if td == "PENDING_OWNER_APPROVAL" else "APPROVED_NOT_COLLECTING",
            "collecting": False, "prereg": "lab/strategy12/PREREG_DRAFT.md"}


def milestone_list(st):
    f, m = st["experiments"]["five_min"], st["experiments"]["maker15"]
    out = []
    if (f.get("trades") or 0) >= 100:
        out.append(("5m-100", f"5m paper test reached the 100-trade screening look (not proof): "
                    f"{f['pnl_after_fees']:+.2f} after fees, win {f['win_rate']}% vs break-even {f['breakeven']}%, "
                    f"95% range per trade {f['ci95_per_trade'][0]:+.2f} to {f['ci95_per_trade'][1]:+.2f}, max drawdown {f['max_drawdown']}. "
                    f"Rule: nothing is judged before 300."))
    if (f.get("trades") or 0) >= 300:
        out.append(("5m-300", "5m paper test reached the pre-registered 300 trades: verdict per grade.py report."))
    if (m.get("fills") or 0) >= 100:
        fh = m["first100"]
        out.append(("maker-100", f"Maker test reached 100 fills. Verdict by its pre-registered rule: {m['verdict']}. "
                    f"Win {fh['win']}% vs break-even {fh['breakeven']}% (needed +3 points), P&L after fees {fh['pnl']:+.2f}. "
                    f"Caveat: simulated fills (trade-through proxy), not executed orders."))
    return out


def incident(component, symptom, action, result, rule):
    os.makedirs(SYS, exist_ok=True)
    with open(os.path.join(SYS, "incidents.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "component": component,
                            "symptom": symptom, "action": action, "result": result, "rule": rule}, sort_keys=True) + "\n")


def build(now=None):
    now = now or datetime.now(timezone.utc).timestamp()
    backlog = jread("lab/claude/BACKLOG.json", {"tasks": []}) or {"tasks": []}
    fees = jread("data/fees/current_snapshot.json", {}) or {}
    st = {
        "generated_utc": datetime.fromtimestamp(now, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo_sha": sha(), "mode": "PAPER_ONLY", "live_execution": "DISABLED", "budget": "$0",
        "experiments": {"five_min": five_min(read("data/report.md")), "maker15": maker(read("data/maker15/report.md")),
                        "phase1_15m": {"state": "FINISHED_REFUTED", "confirmed_by": "Jacob 2026-11-26"},
                        "safe5": safe5(read("data/safe5_report.md"))},
        "strategy1": strategy1(), "agents": agents(), "gemini": gemini_state(), "tests": tests_state(),
        "fees": {"judged_5m": 0.095, "observed_5m": list((fees.get("polymarket_us_btc5m") or {}).get("values", {}).keys()),
                 "observed_15m": list((fees.get("polymarket_us_btc15m") or {}).get("values", {}).keys()),
                 "snapshot_utc": fees.get("generated_utc"), "audit": "lab/fees/FEE_AUDIT.md"},
        "freshness": freshness(now),
        "workflows": sorted(f[:-4] for f in os.listdir(P(".github", "workflows")) if f.endswith(".yml")),
        "owner_decisions": [{"id": t["id"], "question": t["owner_decision_needed"]} for t in backlog["tasks"]
                            if t.get("owner_decision_needed") and t.get("status") != "DONE"],
        "blockers": [{"id": t["id"], "blocker": t["blocker"]} for t in backlog["tasks"] if t.get("status") == "BLOCKED"],
    }
    st["next_task"] = next((t["id"] for t in sorted(backlog["tasks"], key=lambda t: t.get("priority", "Z"))
                            if t.get("status") == "READY"), None)
    return st


def packet(st, backlog):
    f, m, g = st["experiments"]["five_min"], st["experiments"]["maker15"], st["gemini"]
    L = [f"# Claude context packet (generated {st['generated_utc']}, SHA {st['repo_sha'][:7]})", "",
         "Read this, `PROJECT_INSTRUCTIONS.md` and `lab/claude/BACKLOG.json`. Do not re-read the repo to learn state.", "",
         f"- Mode: {st['mode']} · live execution {st['live_execution']} · budget {st['budget']}",
         f"- 5m (frozen v18+): {f['trades']}/100 screening, {f['trades']}/300 research · {f['pnl_after_fees']:+.2f} after fees · "
         f"win {f['win_rate']}% vs break-even {f['breakeven']}%" if f.get("trades") is not None else "- 5m: report not found",
         f"- Maker15 (STOPPED {m.get('stopped')}, archived): {m['fills']} fills · first-100 verdict {m['verdict']} · all fills {m['pnl_after_fees_all']:+.2f}"
         if m.get("fills") is not None else "- Maker15: report not found",
         f"- SAFE forward test (safe5-v1): {st['experiments']['safe5']['state']} · {st['experiments']['safe5']['trades']}/300 trades",
         f"- Strategy #1: {st['strategy1']['state']} (trend definition {st['strategy1']['trend_definition']})",
         f"- Agents: {st['agents']['green']}/{st['agents']['total']} green · tests: {st['tests']}",
         f"- Gemini: {g['state']}" + (f" ({g.get('detail')})" if g.get("detail") else ""),
         f"- Fees: judged 5m {st['fees']['judged_5m']} · observed 5m {st['fees']['observed_5m']} · 15m {st['fees']['observed_15m']}",
         "- Freshness: " + ", ".join(f"{k} {v['state']}" for k, v in st["freshness"].items()), "",
         "## Owner decisions open"] + [f"- {d['id']}: {d['question']}" for d in st["owner_decisions"]] + ["", "## Blockers"] + \
        [f"- {b['id']}: {b['blocker']}" for b in st["blockers"]] + ["", f"## Next task: {st['next_task']}", "",
         "## Hard rules", "- Paper only, $0, no credentials, no order code, no new schedule or data collection without Jacob.",
         "- Frozen: agent.py scoring, grade.py scoring, maker15.py, backtest15.py, PREREG files, fee fingerprints (tests/test_fees.py).",
         "- Run `python -m pytest -q tests` before and after any change."]
    return "\n".join(L) + "\n"


def main(post=False):
    st = build()
    os.makedirs(SYS, exist_ok=True)
    os.makedirs(P("lab", "claude"), exist_ok=True)
    prev = jread("data/system/status.json", {}) or {}
    for name, v in st["freshness"].items():                     # self-heal journal: mark + record state changes only
        was = ((prev.get("freshness") or {}).get(name) or {}).get("state")
        if was and was != v["state"]:
            incident(name, f"freshness {was} -> {v['state']} (age {v['latest_age_h']}h, limit {v['limit_h']}h)",
                     "marked " + v["state"], "reported", "status_build.freshness")
    json.dump(st, open(os.path.join(SYS, "status.json"), "w", encoding="utf-8"), indent=1, sort_keys=True)
    backlog = jread("lab/claude/BACKLOG.json", {"tasks": []})
    open(P("lab", "claude", "CONTEXT_PACKET.md"), "w", encoding="utf-8").write(packet(st, backlog))
    json.dump({"sha": st["repo_sha"], "generated_utc": st["generated_utc"], "next_task": st["next_task"],
               "tests": st["tests"], "agents_green": st["agents"]["green"], "live_execution": st["live_execution"]},
              open(P("lab", "claude", "STATE.json"), "w", encoding="utf-8"), indent=1, sort_keys=True)
    done = jread("data/system/milestones.json", {"announced": {}}) or {"announced": {}}
    new = [(k, txt) for k, txt in milestone_list(st) if k not in done["announced"]]
    hook = os.getenv("DISCORD_RESEARCH_WEBHOOK", "")
    for k, txt in new:
        sent = False
        if post and hook:
            import requests
            try:
                r = requests.post(hook, json={"username": "Polybot HQ milestones", "embeds": [{
                    "title": f"📍 Milestone: {k}", "description": txt + "\nPaper research only · not a trade instruction.",
                    "color": 0x5865F2}]}, timeout=10)
                sent = r.status_code in (200, 204)
            except Exception:
                sent = False
        if sent:                                                 # recorded only after real delivery
            done["announced"][k] = {"utc": st["generated_utc"], "text": txt, "posted": True}
        print(("POSTED " if sent else "PENDING (not posted) ") + k + ": " + txt)
    json.dump(done, open(os.path.join(SYS, "milestones.json"), "w", encoding="utf-8"), indent=1, sort_keys=True)
    print(json.dumps({k: st[k] for k in ("repo_sha", "live_execution", "next_task")}))
    return st


if __name__ == "__main__":
    main(post="--post" in sys.argv)
