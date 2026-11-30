---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 55 | 35 | 60% | -1.98 |
| maker | 1-min BTC move mid | 54 | 37 | 76% | +0.67 |
| maker | 1-min BTC move high | 53 | 33 | 88% | +1.21 |
| maker | distance to target low | 55 | 46 | 59% | -0.03 |
| maker | distance to target mid | 54 | 34 | 79% | -0.42 |
| maker | distance to target high | 53 | 25 | 96% | +0.30 |
| 5m | BTC volatility low | 78 alerts | 37 buyable at 30s | picks right 51% | -66.42 total |
| 5m | BTC volatility mid | 78 alerts | 23 buyable at 30s | picks right 67% | +29.16 total |
| 5m | BTC volatility high | 76 alerts | 19 buyable at 30s | picks right 58% | -49.12 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
