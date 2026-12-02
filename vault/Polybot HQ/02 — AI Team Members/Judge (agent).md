---
polybot_auto: true
updated: 2026-12-02 17:07 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 147 fills / 226 posted · screening 147/100 fills
P&L -115.55 · **per posted order -0.51** (95% by 4-hour blocks: -1.19 to +0.22, 35 blocks)
Win of fills 101/147 = 68.7% (95% 61%-76%) vs break-even 72.9% · contract-weighted 57.6% vs 62.7%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 100 simulated trades from 313 alerts · screening 100/100 · research 100/300
P&L -127.91 · per alert -0.409 · win 42/100 (33%-52%) vs break-even 45%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 392/712 (51%-59%) · 60-70%: won 410/614 (63%-70%) · 70-80%: won 291/368 (75%-83%) · 80-90%: won 243/268 (87%-94%)
Brier: model 0.2012 vs market 0.2063 on 1835 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
