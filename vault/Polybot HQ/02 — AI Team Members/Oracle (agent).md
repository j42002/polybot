---
polybot_auto: true
updated: 2026-12-02 22:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Oracle

> [!abstract] 🟢 implemented · self-test passed
> Stress tests and simulated screening outcomes

## Latest findings
Expected P&L per posted order at the live win rate (80%): +0.10
…at the historical AGREE win rate (78.1%): **-0.11**
…with the 0.0175 maker fee at the live rate: +0.07
Win probability needed to break even with this price mix and these fill rates: **79.0%**
If the true win rate were the historical 78.1%, the frozen 100-fill screen (+3 points) would still PASS in 71% of 2,000 simulations: the screen is a first look, not proof.
Assumes the observed fill rates (when right / when wrong) and price mix stay the same.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
