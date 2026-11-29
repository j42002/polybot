---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [results, agents]
---
# 🧭 Agent Findings (latest)

# Polybot HQ specialist agents

Generated 2026-11-29 08:38 UTC. Deterministic Python checks, read-only, $0. Status 🟢 = self-test with planted failures passed AND the check ran on real data in this run. Nothing here changes a strategy or experiment.

| | Agent | Folded in | Job | Self-test | Flags |
|---|---|---|---|---|---|
| 🟢 | Velocity | Expiration Guard | Latency, quote lifetime, 30s deadline consistency | passed | 0 |
| 🟢 | Titan | Liquidity Intelligence | Size availability, fill volume, quote freshness | passed | 64 |
| 🟢 | Ghost | Market Stability Monitor (data) | Anomalies and missing data in public feeds | passed | 6 |
| 🟢 | Hawk | Market Stability Monitor (regimes) | Descriptive results by volatility / momentum | passed | 0 |
| 🟢 | Judge | Confidence Auditor, Profit Validator | Independent stats, calibration, simulated vs executable | passed | 0 |
| 🟢 | Nemesis | Loss Intelligence | Red-team challenges, every loss explained | passed | 5 |
| 🟢 | Oracle | - | Stress tests and simulated screening outcomes | passed | 0 |
| 🟢 | Chronos | - | Coverage timeline, gaps, versions, provenance | passed | 0 |
| 🟢 | Mirror | - | Kalshi vs Polymarket US: fees, settlement and same-moment prices | passed | 0 |
| 🟢 | Overwatch | Mechanic | Workflow failures, data freshness, relay health | passed | 1 |
| 🟢 | Genesis | - | Pre-registration template and validator | passed | 1 |
| 🟢 | Evolution | - | Proposal-only hypotheses from measured patterns | passed | 0 |
| 🟢 | Cortex | Archive, Nexus | Shared registry for the vault and relay (this file's output) | passed | 0 |

Existing roles keep their duties: Data Auditor (team_checks.py), Quant Analyst (team_checks.py), Risk Sentinel (team_checks.py), Maker QC audit (audit_maker15.py), Relay (Nexus queue) (relay.py), Vault sync (Archive) (vault_sync.py)

## Velocity (+ Expiration Guard)

Delivered alerts watched: 179 · first price-crossing slot: 5s 105, 10s 2, 20s 7, 30s 11, 45s 8, 60s 10, none 36
Crossed only after the 30s deadline (45/60s): 18 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 635 ms, worst 3913 ms
Picks right 109/179 · same 54 tickets at every delay: 5s -34.35 · 10s -36.51 · 20s -24.04 · 30s -26.32 · dropouts 5s→30s: 20 (right 15)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Titan (+ Liquidity Intelligence)

5m: 30s ask size logged on 179/179 alerts · size >= $10 at 30s: 164 yes / 15 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 17x, median 25754x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 45/125 orders; marketable at post 19/125

## Ghost (+ Market Stability Monitor (data))

5m checks with no market quote: 110/5015 (2.2%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 0/4481
Coinbase proxy disagrees with the official settlement: 39/997 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 6/96
Maker: stale recorded quotes 45/125 (see Titan)

## Hawk (+ Market Stability Monitor (regimes))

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

## Judge (+ Confidence Auditor, Profit Validator)

**Maker (15m)**: 81 fills / 125 posted · screening 81/100 fills
P&L -37.07 · **per posted order -0.30** (95% by 4-hour blocks: -1.10 to +0.56, 17 blocks)
Win of fills 57/81 = 70.4% (95% 60%-79%) vs break-even 74.3% · contract-weighted 65.3% vs 68.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 54 simulated trades from 179 alerts · screening 54/100 · research 54/300
P&L -26.32 · per alert -0.147 · win 25/54 (34%-59%) vs break-even 48%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 217/383 (52%-62%) · 60-70%: won 206/313 (60%-71%) · 70-80%: won 154/203 (70%-81%) · 80-90%: won 117/129 (84%-95%)
Brier: model 0.2049 vs market 0.2127 on 988 rounds (lower = sharper; sharper is not profit)

## Nemesis (+ Loss Intelligence)

**Challenges**
- Maker signal right on 81% of 125 posted orders, but the same AGREE signal won 78.1% (break-even 80.9%) on 2022 historical trades. Expect regression toward history.
- Adverse selection: fill rate 56% when right vs 100% when wrong. Unfilled 'wins' are not earnings.
- Price risk: 32 fills at 85c+ earn about +0.88 each when right; one loss costs up to -9.96. A high win rate on expensive contracts can still lose.
- Independence: 125 orders over 4 calendar day(s). Few independent periods: one regime can explain it all.
- 5m survivorship: picks right on 61% of all alerts but 46% of the ones still buyable at 30s.

**Every loss (Loss Intelligence)**
| Test | Market | Entry | P&L | Time | Context | Context | Fill |
|---|---|---|---|---|---|---|---|
| maker | M-26NOV261145-45 | Down at 0.52 x19 | -9.88 | 11h ET | move 45 | dist 7 | filled +1s |
| maker | M-26NOV261845-45 | Down at 0.45 x22 | -9.90 | 18h ET | move 10 | dist 8 | filled +84s |
| maker | M-26NOV262000-00 | Up at 0.51 x19 | -9.69 | 19h ET | move 12 | dist 3 | filled +14s |
| maker | M-26NOV262030-30 | Down at 0.82 x12 | -9.84 | 20h ET | move 6 | dist 58 | filled +1s |
| maker | M-26NOV270415-15 | Up at 0.58 x17 | -9.86 | 04h ET | move 9 | dist 27 | filled +27s |
| maker | M-26NOV271215-15 | Down at 0.61 x16 | -9.76 | 12h ET | move 22 | dist 31 | filled +1s |
| maker | M-26NOV271545-45 | Down at 0.95 x10 | -9.50 | 15h ET | move 9 | dist 68 | filled +45s |
| maker | M-26NOV271600-00 | Up at 0.56 x17 | -9.52 | 15h ET | move 7 | dist 4 | filled +1s |
| maker | M-26NOV271700-00 | Up at 0.66 x15 | -9.90 | 16h ET | move 17 | dist 2 | filled +4s |
| maker | M-26NOV271745-45 | Down at 0.83 x12 | -9.96 | 17h ET | move 6 | dist 55 | filled +1s |
| maker | M-26NOV271845-45 | Down at 0.55 x18 | -9.90 | 18h ET | move 1 | dist 10 | filled +1s |
| maker | M-26NOV272315-15 | Down at 0.34 x29 | -9.86 | 23h ET | move 3 | dist 6 | filled +40s |
| maker | M-26NOV280430-30 | Down at 0.76 x13 | -9.88 | 04h ET | move 1 | dist 24 | filled +6s |
| maker | M-26NOV280600-00 | Down at 0.77 x12 | -9.24 | 05h ET | move 2 | dist 44 | filled +1s |
| maker | M-26NOV280715-15 | Down at 0.48 x20 | -9.60 | 07h ET | move 40 | dist 9 | filled +1s |
| maker | M-26NOV281215-15 | Down at 0.48 x20 | -9.60 | 12h ET | move 2 | dist 0 | filled +1s |
| maker | M-26NOV281530-30 | Up at 0.62 x16 | -9.92 | 15h ET | move 3 | dist 5 | filled +113s |
| maker | M-26NOV281715-15 | Down at 0.62 x16 | -9.92 | 17h ET | move 19 | dist 22 | filled +90s |
| maker | M-26NOV281815-15 | Down at 0.47 x21 | -9.87 | 18h ET | move 11 | dist 21 | filled +80s |
| maker | M-26NOV282100-00 | Down at 0.46 x21 | -9.66 | 20h ET | move 16 | dist 8 | filled +5s |
| maker | M-26NOV282130-30 | Up at 0.82 x12 | -9.84 | 21h ET | move 3 | dist 12 | filled +1s |
| maker | M-26NOV282330-30 | Down at 0.74 x13 | -9.62 | 23h ET | move 6 | dist 22 | filled +1s |
| maker | M-26NOV282345-45 | Up at 0.7 x14 | -9.80 | 23h ET | move 2 | dist 7 | filled +58s |
| maker | M-26NOV290045-45 | Down at 0.93 x10 | -9.30 | 00h ET | move 6 | dist 43 | filled +13s |
| 5m | 1-25-2005z | Up at 0.3 | -10.66 | 15h ET | alert 0.42 cap 0.52 | 237.3s left | - |
| 5m | 1-25-2240z | Up at 0.33 | -10.64 | 17h ET | alert 0.37 cap 0.5 | 205.2s left | - |
| 5m | 1-26-0755z | Up at 0.39 | -10.58 | 02h ET | alert 0.37 cap 0.41 | 238.1s left | - |
| 5m | 1-26-1215z | Down at 0.38 | -10.59 | 07h ET | alert 0.41 cap 0.54 | 237.9s left | - |
| 5m | 1-26-1225z | Down at 0.36 | -10.61 | 07h ET | alert 0.39 cap 0.45 | 207.9s left | - |
| 5m | 1-26-1935z | Down at 0.74 | -10.25 | 14h ET | alert 0.69 cap 0.75 | 207.8s left | - |
| 5m | 1-27-0730z | Down at 0.36 | -10.61 | 02h ET | alert 0.35 cap 0.48 | 206.5s left | - |
| 5m | 1-27-0930z | Down at 0.37 | -10.60 | 04h ET | alert 0.36 cap 0.42 | 206.9s left | - |
| 5m | 1-27-1020z | Down at 0.62 | -10.36 | 05h ET | alert 0.69 cap 0.74 | 236.4s left | - |
| 5m | 1-27-1930z | Down at 0.41 | -10.56 | 14h ET | alert 0.53 cap 0.61 | 236.9s left | - |
| 5m | 1-27-1955z | Down at 0.49 | -10.48 | 14h ET | alert 0.5 cap 0.54 | 206.9s left | - |
| 5m | 1-27-2025z | Down at 0.43 | -10.54 | 15h ET | alert 0.44 cap 0.5 | 206.9s left | - |
| 5m | 1-27-2345z | Down at 0.46 | -10.51 | 18h ET | alert 0.56 cap 0.63 | 206.9s left | - |
| 5m | 1-28-0340z | Down at 0.52 | -10.46 | 22h ET | alert 0.52 cap 0.57 | 236.4s left | - |
| 5m | 1-28-0825z | Down at 0.4 | -10.57 | 03h ET | alert 0.41 cap 0.46 | 208.3s left | - |
| 5m | 1-28-1225z | Down at 0.54 | -10.44 | 07h ET | alert 0.49 cap 0.55 | 205.7s left | - |
| 5m | 1-28-1350z | Down at 0.42 | -10.55 | 08h ET | alert 0.41 cap 0.45 | 238.5s left | - |
| 5m | 1-28-2055z | Down at 0.38 | -10.59 | 15h ET | alert 0.36 cap 0.44 | 207.8s left | - |
| 5m | 1-28-2330z | Down at 0.59 | -10.39 | 18h ET | alert 0.53 cap 0.61 | 236.4s left | - |
| 5m | 1-29-0055z | Down at 0.45 | -10.52 | 19h ET | alert 0.59 cap 0.65 | 206.9s left | - |
| 5m | 1-29-0100z | Down at 0.36 | -10.61 | 20h ET | alert 0.37 cap 0.43 | 236.8s left | - |
| 5m | 1-29-0215z | Down at 0.5 | -10.47 | 21h ET | alert 0.51 cap 0.57 | 238.3s left | - |
| 5m | 1-29-0240z | Down at 0.41 | -10.56 | 21h ET | alert 0.44 cap 0.5 | 208.3s left | - |
| 5m | 1-29-0250z | Down at 0.39 | -10.58 | 21h ET | alert 0.39 cap 0.48 | 234.5s left | - |
| 5m | 1-29-0310z | Down at 0.56 | -10.42 | 22h ET | alert 0.59 cap 0.63 | 207.2s left | - |
| 5m | 1-29-0420z | Down at 0.47 | -10.50 | 23h ET | alert 0.37 cap 0.49 | 238.3s left | - |
| 5m | 1-29-0515z | Down at 0.31 | -10.66 | 00h ET | alert 0.49 cap 0.53 | 236.8s left | - |
| 5m | 1-29-0550z | Down at 0.17 | -10.79 | 00h ET | alert 0.35 cap 0.43 | 207.5s left | - |
| 5m | 1-29-0725z | Down at 0.59 | -10.39 | 02h ET | alert 0.68 cap 0.78 | 238.4s left | - |

## Oracle

Expected P&L per posted order at the live win rate (81%): -0.14
…at the historical AGREE win rate (78.1%): **-0.46**
…with the 0.0175 maker fee at the live rate: -0.17
Win probability needed to break even with this price mix and these fill rates: **82.0%**
If the true win rate were the historical 78.1%, the frozen 100-fill screen (+3 points) would still PASS in 58% of 2,000 simulations: the screen is a first look, not proof.
Assumes the observed fill rates (when right / when wrong) and price mix stay the same.

## Chronos

Maker windows logged 263 of ~263 in its span · coverage gaps over 22 min: 0
5m settled rounds recorded 1085 · gaps over 7.5 min: 35 (longest 1.2 h)
5m ticket versions in the experiment: {'v19': 99, 'v20': 6, 'v21': 74}
Provenance: 5m prices = Polymarket US gateway (/bbo, /book fallback) · 5m winners = Polymarket US settlementPx · BTC = Coinbase · maker quotes = Kalshi /markets list · maker fills = Kalshi public trades · 15m history = Kalshi candles (Phase 1).

## Mirror

| | Kalshi KXBTC15M | Polymarket US BTC 15m / 5m |
|---|---|---|
| Taker fee | round-up of 0.07 x C x P x (1-P) | feeCoefficient x P x (1-P) per share (5m bot assumes 0.095) |
| Maker fee | only on listed series (0.0175); this series reads 'quadratic' (none) | not modelled (taker-only tests) |
| Settlement | BRTI 60s average | BRTI 60s average |
| Settlement agreement (Phase 1) | 696/696 windows identical | |
Matched events on two venues are the same event, not independent evidence.
Live snapshots at the maker decision time: 123 · Polymarket US quote found: 108 · missing {'event_none': 15}
Same moment: the two reads are at most 0.06s apart.
Maker's chosen side, ask on both venues: 53 pairs · Polymarket minus Kalshi: median -0.2c, mean -1.0c · Polymarket cheaper 28, same 7, Kalshi cheaper 18 · gaps of 5c or more: 12
Quoted prices before fees. Small sample: descriptive only, no PASS/FAIL rule.
Polymarket US feeCoefficient seen live: 15m [0.11] · 5m [0.11] (the 5m bot scores with 0.095)

## Overwatch (+ Mechanic)

**Flags:** claude fast reply: 1 failed in 24h
Workflows active in the last 24h: 8 · runs 86 · failed 1
5m tickets data: last update 0.2 h ago (limit 6 h)
maker15 orders: last update 0.6 h ago (limit 3 h)
maker15 audit: last update 0.4 h ago (limit 6 h)
vault: last update 0.9 h ago (limit 6 h)
Relay: 15 requests tracked, 0 cards waiting for Discord

## Genesis

Template: lab/templates/PREREG_TEMPLATE.md
15m Phase 1 PREREG: missing: PASS/FAIL verdict rule (exploratory by design: it reports results but sets no PASS/FAIL)
maker15 PREREG: all required sections present

## Evolution

- 5m: correct calls are priced in within 5-30s. Hypothesis to pre-register later: alerts sent with more time left, or faster delivery, keep more correct calls buyable. Needs a Genesis PREREG and Jacob's approval.
- Maker: fills cluster in losing outcomes. Hypothesis: the edge, if any, is in the signal, not the resting price; compare with a taker baseline at real prices before any new maker variant.
- Maker: profit depends on the signal staying above its historical win rate. Track the live rate against history as fills grow; no change to the frozen test.
Proposal only. Nothing is tested, tuned or launched by Evolution. New strategy work is paused by Jacob (2026-11-26).

## Cortex (+ Archive, Nexus)

Writes lab/agents/status.json (read by vault_sync for agent profiles) and lab/agents/report.md; the relay request queue is Nexus's coordination list.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
