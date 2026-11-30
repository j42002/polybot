---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [results, agents]
---
# 🧭 Agent Findings (latest)

# Polybot HQ specialist agents

Generated 2026-11-30 09:45 UTC. Deterministic Python checks, read-only, $0. Status 🟢 = self-test with planted failures passed AND the check ran on real data in this run. Nothing here changes a strategy or experiment.

| | Agent | Folded in | Job | Self-test | Flags |
|---|---|---|---|---|---|
| 🟢 | Velocity | Expiration Guard | Latency, quote lifetime, 30s deadline consistency | passed | 0 |
| 🟢 | Titan | Liquidity Intelligence | Size availability, fill volume, quote freshness | passed | 79 |
| 🟢 | Ghost | Market Stability Monitor (data) | Anomalies and missing data in public feeds | passed | 6 |
| 🟢 | Hawk | Market Stability Monitor (regimes) | Descriptive results by volatility / momentum | passed | 0 |
| 🟢 | Judge | Confidence Auditor, Profit Validator | Independent stats, calibration, simulated vs executable | passed | 0 |
| 🟢 | Nemesis | Loss Intelligence | Red-team challenges, every loss explained | passed | 5 |
| 🟢 | Oracle | - | Stress tests and simulated screening outcomes | passed | 0 |
| 🟢 | Chronos | - | Coverage timeline, gaps, versions, provenance | passed | 0 |
| 🟢 | Mirror | - | Kalshi vs Polymarket US: fees, settlement and same-moment prices | passed | 0 |
| 🟢 | Overwatch | Mechanic | Workflow failures, data freshness, relay health | passed | 0 |
| 🟢 | Genesis | - | Pre-registration template and validator | passed | 1 |
| 🟢 | Evolution | - | Proposal-only hypotheses from measured patterns | passed | 0 |
| 🟢 | Cortex | Archive, Nexus | Shared registry for the vault and relay (this file's output) | passed | 0 |

Existing roles keep their duties: Data Auditor (team_checks.py), Quant Analyst (team_checks.py), Risk Sentinel (team_checks.py), Maker QC audit (audit_maker15.py), Relay (Nexus queue) (relay.py), Vault sync (Archive) (vault_sync.py)

## Velocity (+ Expiration Guard)

Delivered alerts watched: 232 · first price-crossing slot: 5s 120, 10s 3, 20s 10, 30s 20, 45s 9, 60s 12, none 58
Crossed only after the 30s deadline (45/60s): 21 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 648 ms, worst 3913 ms
Picks right 136/232 · same 79 tickets at every delay: 5s -110.92 · 10s -112.97 · 20s -101.85 · 30s -86.38 · dropouts 5s→30s: 33 (right 23)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Titan (+ Liquidity Intelligence)

5m: 30s ask size logged on 232/232 alerts · size >= $10 at 30s: 209 yes / 23 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 12x, median 16754x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 57/153 orders; marketable at post 22/153

## Ghost (+ Market Stability Monitor (data))

5m checks with no market quote: 158/6425 (2.5%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 0/5699
Coinbase proxy disagrees with the official settlement: 53/1279 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 6/123
Maker: stale recorded quotes 57/153 (see Titan)

## Hawk (+ Market Stability Monitor (regimes))

| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 55 | 35 | 60% | -1.98 |
| maker | 1-min BTC move mid | 54 | 37 | 76% | +0.67 |
| maker | 1-min BTC move high | 53 | 33 | 88% | +1.21 |
| maker | distance to target low | 55 | 46 | 59% | -0.03 |
| maker | distance to target mid | 54 | 34 | 79% | -0.42 |
| maker | distance to target high | 53 | 25 | 96% | +0.30 |
| 5m | BTC volatility low | 78 alerts | 37 buyable at 30s | picks right 51% | -66.42 total |
| 5m | BTC volatility mid | 78 alerts | 23 buyable at 30s | picks right 67% | +29.16 total |
| 5m | BTC volatility high | 76 alerts | 19 buyable at 30s | picks right 58% | -49.12 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Judge (+ Confidence Auditor, Profit Validator)

**Maker (15m)**: 105 fills / 162 posted · screening 105/100 fills
P&L -8.67 · **per posted order -0.05** (95% by 4-hour blocks: -0.79 to +0.68, 24 blocks)
Win of fills 78/105 = 74.3% (95% 65%-82%) vs break-even 75.1% · contract-weighted 69.0% vs 69.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 79 simulated trades from 232 alerts · screening 79/100 · research 79/300
P&L -86.38 · per alert -0.372 · win 34/79 (33%-54%) vs break-even 46%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 265/489 (50%-59%) · 60-70%: won 268/402 (62%-71%) · 70-80%: won 194/253 (71%-81%) · 80-90%: won 158/174 (86%-94%)
Brier: model 0.2026 vs market 0.2100 on 1253 rounds (lower = sharper; sharper is not profit)

## Nemesis (+ Loss Intelligence)

**Challenges**
- Maker signal right on 83% of 162 posted orders, but the same AGREE signal won 78.1% (break-even 80.9%) on 2022 historical trades. Expect regression toward history.
- Adverse selection: fill rate 58% when right vs 100% when wrong. Unfilled 'wins' are not earnings.
- Price risk: 42 fills at 85c+ earn about +0.92 each when right; one loss costs up to -9.96. A high win rate on expensive contracts can still lose.
- Independence: 162 orders over 5 calendar day(s). Few independent periods: one regime can explain it all.
- 5m survivorship: picks right on 59% of all alerts but 43% of the ones still buyable at 30s.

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
| maker | M-26NOV290500-00 | Down at 0.68 x14 | -9.52 | 04h ET | move 5 | dist 33 | filled +1s |
| maker | M-26NOV291600-00 | Up at 0.82 x12 | -9.84 | 15h ET | move 11 | dist 17 | filled +9s |
| maker | M-26NOV300300-00 | Down at 0.33 x30 | -9.90 | 02h ET | move 31 | dist 1 | filled +1s |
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
| 5m | 1-29-0905z | Down at 0.4 | -10.57 | 04h ET | alert 0.38 cap 0.43 | 236.5s left | - |
| 5m | 1-29-0950z | Down at 0.22 | -10.74 | 04h ET | alert 0.36 cap 0.44 | 238.1s left | - |
| 5m | 1-29-1110z | Up at 0.25 | -10.71 | 06h ET | alert 0.37 cap 0.41 | 237.1s left | - |
| 5m | 1-29-1255z | Down at 0.38 | -10.59 | 07h ET | alert 0.37 cap 0.43 | 237.2s left | - |
| 5m | 1-29-1600z | Down at 0.52 | -10.46 | 11h ET | alert 0.62 cap 0.69 | 206.8s left | - |
| 5m | 1-29-1805z | Down at 0.62 | -10.36 | 13h ET | alert 0.5 cap 0.62 | 206.2s left | - |
| 5m | 1-29-2045z | Down at 0.54 | -10.44 | 15h ET | alert 0.52 cap 0.59 | 207.0s left | - |
| 5m | 1-29-2255z | Down at 0.3 | -10.66 | 17h ET | alert 0.38 cap 0.46 | 238.3s left | - |
| 5m | 1-30-0025z | Down at 0.28 | -10.68 | 19h ET | alert 0.36 cap 0.41 | 207.9s left | - |
| 5m | 1-30-0435z | Down at 0.19 | -10.77 | 23h ET | alert 0.46 cap 0.53 | 236.6s left | - |
| 5m | 1-30-0455z | Down at 0.42 | -10.55 | 23h ET | alert 0.51 cap 0.61 | 237.1s left | - |
| 5m | 1-30-0655z | Down at 0.37 | -10.60 | 01h ET | alert 0.42 cap 0.5 | 236.4s left | - |
| 5m | 1-30-0705z | Down at 0.26 | -10.70 | 02h ET | alert 0.35 cap 0.43 | 207.1s left | - |
| 5m | 1-30-0740z | Down at 0.24 | -10.72 | 02h ET | alert 0.43 cap 0.48 | 207.3s left | - |
| 5m | 1-30-0755z | Down at 0.33 | -10.64 | 02h ET | alert 0.4 cap 0.48 | 206.4s left | - |
| 5m | 1-30-0800z | Down at 0.14 | -10.82 | 03h ET | alert 0.37 cap 0.45 | 206.6s left | - |

## Oracle

Expected P&L per posted order at the live win rate (83%): +0.08
…at the historical AGREE win rate (78.1%): **-0.52**
…with the 0.0175 maker fee at the live rate: +0.06
Win probability needed to break even with this price mix and these fill rates: **82.6%**
If the true win rate were the historical 78.1%, the frozen 100-fill screen (+3 points) would still PASS in 50% of 2,000 simulations: the screen is a first look, not proof.
Assumes the observed fill rates (when right / when wrong) and price mix stay the same.

## Chronos

Maker windows logged 363 of ~363 in its span · coverage gaps over 22 min: 0
5m settled rounds recorded 1375 · gaps over 7.5 min: 44 (longest 1.2 h)
5m ticket versions in the experiment: {'v19': 99, 'v20': 6, 'v21': 127}
Provenance: 5m prices = Polymarket US gateway (/bbo, /book fallback) · 5m winners = Polymarket US settlementPx · BTC = Coinbase · maker quotes = Kalshi /markets list · maker fills = Kalshi public trades · 15m history = Kalshi candles (Phase 1).

## Mirror

| | Kalshi KXBTC15M | Polymarket US BTC 15m / 5m |
|---|---|---|
| Taker fee | round-up of 0.07 x C x P x (1-P) | feeCoefficient x P x (1-P) per share (5m bot assumes 0.095) |
| Maker fee | only on listed series (0.0175); this series reads 'quadratic' (none) | not modelled (taker-only tests) |
| Settlement | BRTI 60s average | BRTI 60s average |
| Settlement agreement (Phase 1) | 696/696 windows identical | |
Matched events on two venues are the same event, not independent evidence.
Live snapshots at the maker decision time: 223 · Polymarket US quote found: 202 · missing {'event_none': 21}
Same moment: the two reads are at most 0.06s apart.
Maker's chosen side, ask on both venues: 88 pairs · Polymarket minus Kalshi: median +0.0c, mean -0.5c · Polymarket cheaper 39, same 14, Kalshi cheaper 35 · gaps of 5c or more: 19
Quoted prices before fees. Small sample: descriptive only, no PASS/FAIL rule.
Polymarket US feeCoefficient seen live: 15m [0.11] · 5m [0.11] (the 5m bot scores with 0.095)

## Overwatch (+ Mechanic)

No health flags.
Workflows active in the last 24h: 7 · runs 75 · failed 0
5m tickets data: last update 0.4 h ago (limit 6 h)
maker15 orders: last update 0.8 h ago (limit 3 h)
maker15 audit: last update 5.1 h ago (limit 6 h)
vault: last update 5.8 h ago (limit 6 h)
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
