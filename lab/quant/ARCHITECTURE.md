# Polybot Quant Lab: architecture

**Status:** proof of concept on local branch `quant-lab`. Paper only, $0, offline. No schedule, no data collection, no credentials.

The lab is a research layer **beside** Polybot. It reads committed records, writes only immutable experiment records, and changes nothing that grades, posts or runs.

```
data/*.csv (committed, read-only) ──► adapters/polybot_binary.py ──► research/<study>.py ──► experiments/<ID>-v<n>.json
          ▲ allowlist (security/sandbox.py)          │ vendored stats (vendor/vibe_trading)        │ integrity checks (validation/)
          │                                          ▼                                              ▼
   official settlement only            no network · no broker imports · no subprocess · writes only to experiments/
```

## Integration decision

- **Keep Polybot's engines:** `agent.py` (signal and paper tickets), `grade.py` (official settlement, P&L, intervals), the fee registry, `hq_agents.py` (13 QA agents) and the loss audit.
- **Take from Vibe-Trading only two reviewed, pure statistics files**, unmodified and checksum-pinned:
  - purged walk-forward splits and leakage audit;
  - deflated Sharpe, Benjamini-Hochberg, probability of backtest overfitting.
- Nothing else is installed. Upstream's agents, engines and connectors are a design reference only (`CAPABILITIES.md`).

## Prediction-market compatibility

| Mechanic | Vibe-Trading engines | Polybot (existing) |
|---|---|---|
| Binary settlement to $1/$0 | no | yes: `settlementPx` (grade.py) |
| Contract-specific prices (Up vs Down token) | no (one price per symbol) | yes: up/down bid and ask per checkpoint |
| Expiration timestamp per contract | options only (not binary) | yes: 5-minute windows, `t_start + 300` |
| Bid-ask spread | modelled as cost bps | yes: recorded bid and ask |
| Entry delay | bar-level signal timing | yes: 5/10/20/30s checks per ticket |
| Executable quote / unfilled | equity order lifecycle | quote availability per delay (fill not proven) |
| Missing observations | gap handling for bars | kept in the denominator (EXPIRED / UNDELIVERED / no quote) |
| Fees | percent or bps commissions | `coef × P × (1−P)` per share, per-market coefficient, frozen fingerprints |
| Depth | not for binaries | ask size logged, units unverified |
| Settlement disagreement | no | Coinbase vs official tracked (75/2009) |
| Market reference price | no | `priceToBeat` / BRTI |

**Conclusion:** the upstream engines cannot represent these contracts without a rewrite. Polybot's simulation and grading stay authoritative. The lab adds statistics on top through a small offline adapter.

## Research roles mapped onto existing agents (no new running agents)

| Role | Carried by | Gap closed in this PoC |
|---|---|---|
| Alpha Researcher | **Evolution** (proposal-only) + **Genesis** (prereg template) | hypothesis, rationale and fails-if fields required in every record |
| Quantitative Analyst | **Oracle** (EV stress), **Judge** (intervals) | Brier/calibration, block bootstrap, BH correction (vendored) |
| Backtesting Engineer | `grade.py`, `lab/strategy12/replay.py` (digital twin) | chronological stability blocks with a leakage audit (true walk-forward validation applies only when a model is trained) |
| Risk Intelligence Officer | **Titan**, **Judge**, `lab/research/loss_audit.py` | — (existing) |
| Market Microstructure Analyst | **Mirror**, **Ghost**, loss audit §2 | — (book logging awaits approval, L2) |
| Adversarial Researcher | **Nemesis** + `validation/integrity.py` | automated rejection of look-ahead, no-cost, no-holdout, uncorrected, too-good results |
| Scientific Judge | **Judge** + `registry.final_verdict` | verdict caps: exploratory ≤ PROMISING — UNCONFIRMED; `permits_trading` is always false |
| Knowledge Architect | `vault_sync.py`, **Chronos**, **Cortex** | experiment records become vault notes (proposed, below) |

## Research lifecycle (each step has a record field)

1. Question (`question`)
2. Hypothesis (`hypothesis`)
3. Economic rationale (`rationale`)
4. Data availability: the adapter raises `DataUnavailable`, and the record becomes UNTESTED.
5. Preregistration draft: Genesis template; `prereg`.
6. Owner approval, when new data or a schedule is needed.
7. Offline simulation, run inside `sandbox()`.
8. Statistical validation (`integrity.validate`).
9. Adversarial review: the Nemesis checklist plus the debate log below.
10. ChatGPT QC, via the packet in `reports/`.
11. Final verdict (`final_verdict`): UNTESTED · INCONCLUSIVE · REFUTED · PROMISING — UNCONFIRMED · REPLICATED IN SIMULATION.
12. Permanent storage: an immutable `experiments/<ID>-v<n>.json`. A changed analysis is a new version. Saving refuses to overwrite.

Every record carries the experiment id, version, dataset sha256s and filters, code commit, vendored-file hashes, methodology, limitations and results. `registry.verify()` re-hashes the inputs and names any that changed.

## Statistical integrity rules

- Exploratory work (seen data) is labelled and capped.
- Confirmatory work needs a prereg written before new data.
- Chronological order only. Splits are audited for boundary leakage. A frozen model gets stability blocks, not walk-forward claims.
- Blocks of at least 5 days for intervals; rounds within a day are not independent.
- Multiple hypotheses need BH or a deflated Sharpe.
- Baseline: the market's own price, never 50%.
- Costs come from the fee registry, and frozen fee formulas can't change (`tests/test_fees.py`).
- No scoring formula is changed after seeing results.

## Loss intelligence (design; reads, never modifies)

Sources and what is established so far (*E = established in the records, P = possible explanation*):

| Source | Finding |
|---|---|
| 5m v18+ (loss audit 2026-12-02) | *E:* picks right 59.6% vs 50.8% break-even · *E:* at 30s, right calls are buyable 22% of the time vs 47% for wrong calls · *E:* the cohort loses even at zero fee · *P:* adverse selection through fast repricing |
| QL-0001 v3 (this PoC) | *E (exploratory, 1,925 matched rounds):* the model's P(Up) beats the market mid at 4:00 left but not at 3:30 · *P:* the model's information is priced in within about 30s · confirmation only via preregistered QL-0002 |
| maker15 (stopped) | *E:* failed its prereg at 100 fills (74.0% vs 75.3%) · *E:* fills 100% when wrong vs 58% when right · *P:* structural adverse selection of resting bids |
| 15m Phase 1 (refuted) | *E:* 78.1% vs 80.9% break-even: high win rate, negative EV |
| SAFE (running) | read only from `data/safe5_report.md`; never computed against mid-run |

The loss-taxonomy columns per experiment are:
- weak signal (Brier vs market);
- costs (fee sensitivity);
- delay (availability by delay);
- calibration (bins);
- liquidity (depth, unknown);
- missing data (denominator);
- unrealistic assumptions (fill proxy);
- noise (interval spans zero).

## Obsidian intelligence core (proposed; mirrors, never a second truth)

Under `vault/Polybot HQ/12 — Quant Lab/`, generated by `vault_sync.py` from `lab/quant/experiments/*.json`, `lab/EXPERIMENTS.json` and `data/system/status.json`:
- **Quant Lab Headquarters**
- **Hypothesis Registry**
- **Experiment Archive** (one note per record)
- **Failed Strategies** (REFUTED and STOPPED listed first, so failures are as easy to find as wins)
- **Statistical Evidence**
- **Risk Intelligence**
- **Market Mechanics** (Polymarket US binary rules, fees)
- **Agent Responsibilities** (table above)
- **Security Policies** (`CAPABILITIES.md`)
- **Owner Decisions** (from BACKLOG)
- **ChatGPT Review Reports**

Each note front-matter holds: sources, generated time, status, related experiments, confidence (the verdict), and open questions. Not built in this PoC: it changes the vault generator, so it is next after review.

## AI debate room (design; advisory only)

- **Log:** append-only `lab/debate/claims.jsonl`. One line per claim: `claim`, `evidence` (record ids, file:line), `counterargument`, `alternative_explanation`, `required_verification`, `verdict` (SUPPORTED, NOT SUPPORTED, or INSUFFICIENT EVIDENCE), `unresolved`, `source` (agent or AI), `timestamp`.
- **Rules:**
  - Agreement between agents is not evidence; only a record or a test moves a verdict.
  - Any role may answer "insufficient evidence."
  - Posts reuse the existing relay to #ai-team-chat or #research-reports. Never #polybot, no new schedule, no higher relay cap.

## Research command center (spec only; nothing hosted)

A read-only page built from `data/system/status.json` plus `lab/quant/experiments/*.json`. Panels:
- department status by role;
- the 13 agents' health;
- completed experiments with verdicts;
- failed hypotheses;
- pending owner decisions;
- backtest evidence with intervals;
- restrictions banner (PAPER ONLY · LIVE DISABLED · $0);
- reproducibility (inputs changed since record: yes/no);
- recent discoveries.

Every money figure carries "SIMULATED", and there is no field for real P&L.
