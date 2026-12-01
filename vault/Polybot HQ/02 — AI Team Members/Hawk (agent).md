---
polybot_auto: true
updated: 2026-12-01 17:17 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 63 | 41 | 63% | -1.51 |
| maker | 1-min BTC move mid | 62 | 44 | 70% | +0.24 |
| maker | 1-min BTC move high | 62 | 39 | 87% | +1.00 |
| maker | distance to target low | 63 | 53 | 60% | +0.19 |
| maker | distance to target mid | 62 | 39 | 74% | -0.69 |
| maker | distance to target high | 62 | 32 | 94% | +0.20 |
| 5m | BTC volatility low | 95 alerts | 45 buyable at 30s | picks right 56% | -53.06 total |
| 5m | BTC volatility mid | 95 alerts | 25 buyable at 30s | picks right 61% | -3.26 total |
| 5m | BTC volatility high | 94 alerts | 24 buyable at 30s | picks right 61% | -53.07 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
