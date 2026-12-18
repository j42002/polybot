---
polybot_auto: true
updated: 2026-12-18 06:28 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 77 | 51 | 65% | -1.29 |
| maker | 1-min BTC move mid | 76 | 52 | 63% | -0.68 |
| maker | 1-min BTC move high | 75 | 46 | 80% | +0.68 |
| maker | distance to target low | 77 | 66 | 59% | -0.18 |
| maker | distance to target mid | 76 | 50 | 68% | -1.17 |
| maker | distance to target high | 75 | 33 | 91% | +0.04 |
| 5m | BTC volatility low | 271 alerts | 98 buyable at 30s | picks right 60% | -65.80 total |
| 5m | BTC volatility mid | 270 alerts | 70 buyable at 30s | picks right 60% | -52.88 total |
| 5m | BTC volatility high | 269 alerts | 45 buyable at 30s | picks right 65% | -58.32 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
