# Future category matrix (Polymarket only, weather excluded)

Read-only scouting. **No strategy exists for any row.** A score says research is feasible, not that an edge exists. High volume is not edge.

Scores come from `lab/categories/category_scan.py`:
- 14 dimensions, each scored 0–2 and weighted.
- Unknowns are never guessed: they lower coverage instead of the score.
- Snapshot 2026-11-30.

| Category | Score | Coverage | Evidence | Season | First research step | Main blocker |
|---|---:|---:|---|---|---|---|
| BTC 15m | 98 | 84% | A | always | Strategy #1, if the owner approves a trend definition | strategy unproven; spread and depth not yet recorded |
| ETH short-duration | 97 | 68% | C | always | **replication only**: the exact frozen BTC rule, never tuned separately | needs a BTC result first; US listing unverified |
| SOL short-duration | 97 | 68% | C | always | replication only | same as ETH |
| NBA games | 76 | 68% | C | Oct–Jun (active) | market calibration and efficiency recorder, no prediction | free trustworthy injury and lineup data |
| MLB games | 71 | 68% | C | Mar–Oct (**off-season now**) | calibration, when the season returns | off-season; pitcher and lineup data |
| Politics / economics | 35 | 68% | C | event-driven | later | few repeats, slow samples |
| Weather | — | — | — | — | **excluded by owner decision** | — |

## Rules

1. Every category starts as a calibration study: is the market price itself well-calibrated? Prediction comes only after a Genesis preregistration and owner approval.
2. Crypto replication: if BTC Strategy #1 ever passes, the identical frozen rule runs on ETH/SOL as an out-of-sample check. If it fails on BTC, it is not re-tuned on another coin.
3. Sports and crypto have different fee coefficients, so an edge in one is never assumed to transfer.
4. Unknown fields (Polymarket US listing, fee, spread, depth for most rows) get filled only from official per-market data. That is backlog task `F2-category-live-scan`, a one-off read.
