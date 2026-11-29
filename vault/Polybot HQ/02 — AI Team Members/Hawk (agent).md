---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 42 | 28 | 54% | -2.59 |
| maker | 1-min BTC move mid | 42 | 31 | 74% | +0.56 |
| maker | 1-min BTC move high | 41 | 22 | 86% | +1.17 |
| maker | distance to target low | 42 | 35 | 51% | -0.93 |
| maker | distance to target mid | 42 | 26 | 77% | -0.22 |
| maker | distance to target high | 41 | 20 | 95% | +0.27 |
| 5m | BTC volatility low | 60 alerts | 28 buyable at 30s | picks right 50% | -50.70 total |
| 5m | BTC volatility mid | 60 alerts | 14 buyable at 30s | picks right 67% | +57.13 total |
| 5m | BTC volatility high | 59 alerts | 12 buyable at 30s | picks right 66% | -32.75 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
