---
polybot_auto: true
updated: 2026-12-02 17:07 UTC
tags: [agents, agents/implemented]
---
# 🟢 Hawk

> [!abstract] 🟢 implemented · self-test passed
> Descriptive results by volatility / momentum
> Folded in: Market Stability Monitor (regimes)

## Latest findings
| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 76 | 50 | 64% | -1.37 |
| maker | 1-min BTC move mid | 75 | 51 | 67% | -0.36 |
| maker | 1-min BTC move high | 75 | 46 | 76% | +0.21 |
| maker | distance to target low | 76 | 65 | 58% | -0.30 |
| maker | distance to target mid | 75 | 49 | 67% | -1.28 |
| maker | distance to target high | 75 | 33 | 91% | +0.04 |
| 5m | BTC volatility low | 105 alerts | 48 buyable at 30s | picks right 55% | -67.13 total |
| 5m | BTC volatility mid | 104 alerts | 26 buyable at 30s | picks right 63% | +37.15 total |
| 5m | BTC volatility high | 104 alerts | 26 buyable at 30s | picks right 61% | -97.93 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
