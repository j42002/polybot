# Pre-registration DRAFT: SAFE forward test (Polymarket US BTC 5m)

**Status: awaiting Jacob's approval. Merging the PR that adds safe5.py is the approval; collection starts only after that merge.** Requested by ChatGPT (research director QC, 2026-12-02), which said not to launch without Jacob's approval. The rules below do not change after the merge. Kept separate from the frozen 5m v18+ experiment (agent.py, grade.py) and from the stopped maker15 test; neither is changed.

## Why test it
Existing SAFE data, exploratory only (data/safe_stats.json, recomputed 2026-12-02):
- 155 bets, one per market (155 distinct markets, no duplicates). 101 at 3:00 left, 54 at 2:00 left.
- 153 of 155 come from the frozen v18+ model (single model_id `rw-m1.4-c0.88-b15`). The rule has not changed since v7, which predates v18. So the sample is **not** contaminated by pre-v18 bugs (correction to the earlier "mixed versions" description).
- v18+ only: hit 85.6% vs break-even 72.2%.

Why that is still not evidence:
1. **No tap delay.** Bets are priced at the checkpoint quote. SAFE tickets were paused at v10 because late-window favorites reprice faster than a human can tap. The 5m tickets show the same effect: the side was right 60% of the time, but trades lost after the delay.
2. **Multiple testing.** SAFE is one of about 20 strategy × checkpoint cells in data/report.md, picked after looking.
3. Size at the ask is not verified, and n = 155 < 300.

## Data (public, $0)
- Same feeds as agent.py: Coinbase BTC spot and the Polymarket US btc-updown-5m book. Same frozen model and SAFE constants (agent.py: SAFE_CHECKPOINTS 180/120, SAFE_PROB 0.75, SAFE_PRICE 0.55-0.85, SAFE_EDGE 0.04).
- Only signals seen live by safe5.py count. It ignores every row written before it started, so the 155 existing bets are excluded.

## Decision rule (no look-ahead)
- At 3:00 left, then at 2:00 left, apply the frozen SAFE rule to the live quote. Take the first checkpoint that qualifies. **Maximum one entry per market.**
- Log-only: no Discord ticket, no human in the loop.

## Entry / fill rule
- Signal time = the moment safe5.py sees the SAFE row that agent.py appended to data/checkpoints.csv, taken **before** any network call. That is after agent.py's own quote read, usually about 1 s later, which is conservative. Re-read the best ask on the chosen side at +5, +10, +20 and +30 s from then.
- **Stale signal:** a row seen more than 10 s after agent.py logged it is rejected and never becomes a trade (counted in the report).
- **Primary: +10 s.** Simulated fill at the +10 s ask, only if that ask is still between 55c and 85c. Otherwise NO TRADE (counted, not traded). Other delays are reported, never used for the verdict.
- A price check whose answer arrives more than 3 s late = unconfirmed = no trade (same as tickets). This is also the stale-quote rule.
- A price check at or after the round's close = unconfirmed = no trade.
- **Edge rule timing:** SAFE's 4c edge is checked once, at the signal, by agent.py. It is **not** re-checked at entry. The model's edge at the entry price is logged and reported as a diagnostic only; it never filters a trade.
- Every delay is graded on its own, whatever the +10 s result was. The other delays are diagnostics and never replace the primary.
- Size: **$10 per trade** (shares = 10 / fill price). Ask size is logged but not verified. Results are "simulated quote availability", not proof that $10 could actually be filled.

## Fees
- Judged at the Polymarket US taker fee used for the 5m experiment: 0.095 × p × (1 − p) per share.
- Sensitivity line (reported, not judged): observed fee 0.11.

## Scoring and verdict
- Unit: one settled market with a simulated fill. Settlement per Polymarket US result.
- Screening look at 100 trades: reported only, **no verdict, no rule changes**.
- Research target: **300 distinct settled paper trades.** The verdict uses **only the first 300 eligible trades in time order** (by round start), and is given only once **all** of those 300 are settled (until then: PENDING SETTLEMENT). Later trades are reported separately and never change it.
- Primary metric: **P&L after fees** at the +10 s tap.
- PASS: total P&L > 0 **and** the lower 95% bound of mean P&L per trade > 0, with the bound **clustered by 4-hour block of round start**, because consecutive BTC rounds can be correlated. The simple (independent-trades) bound is reported as a diagnostic only.
- FAIL: total P&L ≤ 0.
- Anything else: INCONCLUSIVE (no extension without a new pre-registration).
- Also reported: win rate vs average break-even, P&L per trade and per settled signal (no-trades count as $0), fill rate and P&L at each delay, max drawdown, results by checkpoint (3:00 vs 2:00), fee-0.11 sensitivity, and data health (stale signals, failed market lookups, unconfirmed checks, duplicate markets).
- No rule, threshold, model or fee change during the test. Any change ends the cohort and starts a new, separately labelled one.

## Expected duration
About 22 SAFE signals a day historically (155 in 7.1 days). If about half survive the +10 s tap, 300 trades take roughly 4 weeks. This is an estimate, not a deadline.

## Build
- safe5.py: a log-only watcher that imports agent.py helpers, so agent.py stays byte-identical. It runs next to agent.py in the existing polybot job; there is no new schedule.
- Data: data/safe5_signals.csv (one line per market). Report: data/safe5_report.md. Experiment id safe5-v1.

## What would change our mind
- Fewer than half of signals survive the +10 s tap: the edge is only in prices a human cannot get.
- P&L ≤ 0 at 300: SAFE is refuted and archived.
- Positive only at 0.095 but negative at 0.11: report as fee-fragile; not a PASS for real use.

## Revision log
- 2026-12-02, before any data was collected: ChatGPT's SAFE QC review asked for these changes: independent grading per delay, signal time taken before the market lookup, stale-signal and after-close rejection, verdict locked to the first 300 trades, CI clustered by 4-hour block, and the edge-timing and liquidity wording. The +10 s primary was kept. Merging the PR that makes these changes is Jacob's approval.
- 2026-12-02, still before any data was collected: ChatGPT's follow-up review asked for three fixes. (1) Every price check now records the venue's own quote timestamp, and a missing one is flagged as unknown freshness. This is a diagnostic only; the fill rule is unchanged. (2) The verdict waits until all of the first 300 eligible trades are settled. (3) P&L per settled signal uses the same rounds as the P&L. Monitoring was added for: signals the watcher missed, drift in frozen settings, watcher crashes and API errors (data/safe5_runs.csv), the 5-minute bot's loop stalls before vs after SAFE started, and settlements unresolved more than 1 h after close. All of it is reported in the existing report and daily check, with no new schedules. The +10 s primary and the fill and PASS rules are unchanged.
