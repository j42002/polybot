---
polybot_auto: true
updated: 2026-11-30 22:16 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 58 | 37 | 62% | -1.75 |
| maker | 1-min BTC move mid | 57 | 40 | 75% | +0.76 |
| maker | 1-min BTC move high | 57 | 35 | 86% | +0.96 |
| maker | distance to target low | 58 | 49 | 57% | -0.46 |
| maker | distance to target mid | 57 | 35 | 80% | +0.11 |
| maker | distance to target high | 57 | 28 | 96% | +0.31 |
| 5m | BTC volatility low | 88 alerts | 41 buyable at 30s | picks right 55% | -45.44 total |
| 5m | BTC volatility mid | 87 alerts | 24 buyable at 30s | picks right 63% | +12.88 total |
| 5m | BTC volatility high | 87 alerts | 24 buyable at 30s | picks right 56% | -76.84 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
