---
polybot_auto: true
updated: 2026-12-05 08:57 UTC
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
| 5m | BTC volatility low | 135 alerts | 51 buyable at 30s | picks right 57% | -44.73 total |
| 5m | BTC volatility mid | 134 alerts | 41 buyable at 30s | picks right 61% | -55.71 total |
| 5m | BTC volatility high | 134 alerts | 25 buyable at 30s | picks right 61% | -56.82 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
