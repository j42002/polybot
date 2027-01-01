---
polybot_auto: true
updated: 2027-01-01 08:05 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 149 fills / 228 posted · screening 149/100 fills
P&L -99.61 · **per posted order -0.44** (95% by 4-hour blocks: -1.15 to +0.27, 36 blocks)
Win of fills 103/149 = 69.1% (95% 61%-76%) vs break-even 72.6% · contract-weighted 58.3% vs 62.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 324 simulated trades from 1225 alerts · screening 324/100 · research 324/300
P&L -364.87 · per alert -0.298 · win 135/324 (36%-47%) vs break-even 46%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 2215/3961 (54%-57%) · 60-70%: won 2055/3050 (66%-69%) · 70-80%: won 1423/1749 (79%-83%) · 80-90%: won 950/1042 (89%-93%)
Brier: model 0.2031 vs market 0.2088 on 7499 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
