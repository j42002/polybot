---
polybot_auto: true
updated: 2027-01-02 07:41 UTC
tags: [results, agents]
---
# 🧭 Agent Findings (latest)

# Polybot HQ specialist agents

Generated 2027-01-02 07:40 UTC. Deterministic Python checks, read-only, $0. Status 🟢 = self-test with planted failures passed AND the check ran on real data in this run. Nothing here changes a strategy or experiment.

| | Agent | Folded in | Job | Self-test | Flags |
|---|---|---|---|---|---|
| 🟢 | Velocity | Expiration Guard | Latency, quote lifetime, 30s deadline consistency | passed | 0 |
| 🟢 | Titan | Liquidity Intelligence | Size availability, fill volume, quote freshness | passed | 135 |
| 🟢 | Ghost | Market Stability Monitor (data) | Anomalies and missing data in public feeds | passed | 52 |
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

Delivered alerts watched: 1249 · first price-crossing slot: 5s 591, 10s 83, 20s 137, 30s 107, 45s 66, 60s 41, none 224
Crossed only after the 30s deadline (45/60s): 107 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 729 ms, worst 8207 ms
Picks right 760/1248 · same 331 tickets at every delay: 5s -402.36 · 10s -412.20 · 20s -404.69 · 30s -318.93 · dropouts 5s→30s: 327 (right 219)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Titan (+ Liquidity Intelligence)

5m: 30s ask size logged on 1249/1249 alerts · size >= $10 at 30s: 1191 yes / 58 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 12x, median 21506x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 93/226 orders; marketable at post 42/226

## Ghost (+ Market Stability Monitor (data))

5m checks with no market quote: 6044/49025 (12.3%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 7/38645
Coinbase proxy disagrees with the official settlement: 199/9519 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 45/955
Maker: stale recorded quotes 93/226 (see Titan)

## Hawk (+ Market Stability Monitor (regimes))

| Test | Regime | posted | filled | win of fills | P&L per posted |
|---|---|---|---|---|---|
| maker | 1-min BTC move low | 77 | 51 | 65% | -1.29 |
| maker | 1-min BTC move mid | 76 | 52 | 63% | -0.68 |
| maker | 1-min BTC move high | 75 | 46 | 80% | +0.68 |
| maker | distance to target low | 77 | 66 | 59% | -0.18 |
| maker | distance to target mid | 76 | 50 | 68% | -1.17 |
| maker | distance to target high | 75 | 33 | 91% | +0.04 |
| 5m | BTC volatility low | 418 alerts | 150 buyable at 30s | picks right 57% | -154.85 total |
| 5m | BTC volatility mid | 415 alerts | 103 buyable at 30s | picks right 61% | -0.80 total |
| 5m | BTC volatility high | 415 alerts | 78 buyable at 30s | picks right 65% | -163.28 total |
Cells are small and regimes were cut after the fact: description, not findings.

## Judge (+ Confidence Auditor, Profit Validator)

**Maker (15m)**: 149 fills / 228 posted · screening 149/100 fills
P&L -99.61 · **per posted order -0.44** (95% by 4-hour blocks: -1.15 to +0.27, 36 blocks)
Win of fills 103/149 = 69.1% (95% 61%-76%) vs break-even 72.6% · contract-weighted 58.3% vs 62.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 331 simulated trades from 1248 alerts · screening 331/100 · research 331/300
P&L -318.93 · per alert -0.256 · win 140/331 (37%-48%) vs break-even 46%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 2290/4076 (55%-58%) · 60-70%: won 2123/3133 (66%-69%) · 70-80%: won 1464/1795 (80%-83%) · 80-90%: won 969/1066 (89%-92%)
Brier: model 0.2028 vs market 0.2083 on 7642 rounds (lower = sharper; sharper is not profit)

## Nemesis (+ Loss Intelligence)

**Challenges**
- Maker signal right on 80% of 228 posted orders, but the same AGREE signal won 78.1% (break-even 80.9%) on 2022 historical trades. Expect regression toward history.
- Adverse selection: fill rate 57% when right vs 100% when wrong. Unfilled 'wins' are not earnings.
- Price risk: 54 fills at 85c+ earn about +0.88 each when right; one loss costs up to -10.00. A high win rate on expensive contracts can still lose.
- Independence: 228 orders over 7 calendar day(s). Few independent periods: one regime can explain it all.
- 5m survivorship: picks right on 61% of all alerts but 42% of the ones still buyable at 30s.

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
| maker | M-26NOV300630-30 | Up at 0.72 x13 | -9.36 | 06h ET | move 13 | dist 7 | filled +5s |
| maker | M-26NOV300815-15 | Down at 0.56 x17 | -9.52 | 08h ET | move 44 | dist 23 | filled +1s |
| maker | M-26NOV302015-15 | Down at 0.71 x14 | -9.94 | 20h ET | move 0 | dist 60 | filled +1s |
| maker | M-26NOV302300-00 | Down at 0.82 x12 | -9.84 | 22h ET | move 17 | dist 48 | filled +1s |
| maker | M-26DEC010515-15 | Down at 0.84 x11 | -9.24 | 05h ET | move 11 | dist 53 | filled +10s |
| maker | M-26DEC010800-00 | Up at 0.87 x11 | -9.57 | 07h ET | move 10 | dist 97 | filled +4s |
| maker | M-26DEC011400-00 | Up at 0.72 x13 | -9.36 | 13h ET | move 2 | dist 99 | filled +1s |
| maker | M-26DEC011415-15 | Down at 0.1 x100 | -10.00 | 14h ET | move 44 | dist 8 | filled +1s |
| maker | M-26DEC011630-30 | Down at 0.29 x34 | -9.86 | 16h ET | move 34 | dist 16 | filled +7s |
| maker | M-26DEC012045-45 | Up at 0.4 x25 | -10.00 | 20h ET | move 0 | dist 11 | filled +3s |
| maker | M-26DEC020015-15 | Up at 0.3 x33 | -9.90 | 00h ET | move 31 | dist 38 | filled +58s |
| maker | M-26DEC020030-30 | Down at 0.9 x11 | -9.90 | 00h ET | move 2 | dist 72 | filled +7s |
| maker | M-26DEC020115-15 | Up at 0.37 x27 | -9.99 | 01h ET | move 12 | dist 47 | filled +1s |
| maker | M-26DEC020145-45 | Down at 0.33 x30 | -9.90 | 01h ET | move 20 | dist 49 | filled +1s |
| maker | M-26DEC020530-30 | Down at 0.14 x71 | -9.94 | 05h ET | move 70 | dist 58 | filled +1s |
| maker | M-26DEC020600-00 | Down at 0.72 x13 | -9.36 | 05h ET | move 25 | dist 14 | filled +1s |
| maker | M-26DEC020715-15 | Down at 0.72 x13 | -9.36 | 07h ET | move 17 | dist 24 | filled +1s |
| maker | M-26DEC020800-00 | Up at 0.3 x33 | -9.90 | 07h ET | move 22 | dist 20 | filled +1s |
| maker | M-26DEC020830-30 | Up at 0.36 x27 | -9.72 | 08h ET | move 20 | dist 41 | filled +96s |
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
| 5m | 1-30-1105z | Down at 0.13 | -10.83 | 06h ET | alert 0.58 cap 0.62 | 236.3s left | - |
| 5m | 1-30-1230z | Down at 0.55 | -10.43 | 07h ET | alert 0.5 cap 0.59 | 237.6s left | - |
| 5m | 1-30-1335z | Up at 0.53 | -10.45 | 08h ET | alert 0.49 cap 0.55 | 236.6s left | - |
| 5m | 1-30-1655z | Down at 0.43 | -10.54 | 11h ET | alert 0.35 cap 0.43 | 206.4s left | - |
| 5m | 1-30-1705z | Down at 0.3 | -10.66 | 12h ET | alert 0.38 cap 0.42 | 206.4s left | - |
| 5m | 1-30-2050z | Down at 0.23 | -10.73 | 15h ET | alert 0.42 cap 0.49 | 237.1s left | - |
| 5m | 2-01-0615z | Down at 0.36 | -10.61 | 01h ET | alert 0.37 cap 0.46 | 207.4s left | - |
| 5m | 2-01-0650z | Down at 0.27 | -10.69 | 01h ET | alert 0.38 cap 0.45 | 237.1s left | - |
| 5m | 2-01-0815z | Down at 0.23 | -10.73 | 03h ET | alert 0.38 cap 0.44 | 235.2s left | - |
| 5m | 2-01-1700z | Down at 0.72 | -10.27 | 12h ET | alert 0.68 cap 0.79 | 238.1s left | - |
| 5m | 2-01-2040z | Down at 0.23 | -10.73 | 15h ET | alert 0.47 cap 0.51 | 237.4s left | - |
| 5m | 2-02-0915z | Down at 0.21 | -10.75 | 04h ET | alert 0.35 cap 0.4 | 207.9s left | - |
| 5m | 2-02-0950z | Up at 0.39 | -10.58 | 04h ET | alert 0.36 cap 0.41 | 237.5s left | - |
| 5m | 2-02-2210z | Down at 0.32 | -10.65 | 17h ET | alert 0.41 cap 0.47 | 206.1s left | - |
| 5m | 2-02-2315z | Up at 0.53 | -10.45 | 18h ET | alert 0.55 cap 0.65 | 237.0s left | - |
| 5m | 2-03-0000z | Down at 0.32 | -10.65 | 19h ET | alert 0.43 cap 0.53 | 236.7s left | - |
| 5m | 2-03-1005z | Down at 0.44 | -10.53 | 05h ET | alert 0.4 cap 0.44 | 238.4s left | - |
| 5m | 2-03-2020z | Up at 0.33 | -10.64 | 15h ET | alert 0.37 cap 0.41 | 238.0s left | - |
| 5m | 2-04-1235z | Down at 0.55 | -10.43 | 07h ET | alert 0.48 cap 0.56 | 207.4s left | - |
| 5m | 2-04-1345z | Up at 0.24 | -10.72 | 08h ET | alert 0.37 cap 0.42 | 237.3s left | - |
| 5m | 2-04-1525z | Up at 0.38 | -10.59 | 10h ET | alert 0.35 cap 0.41 | 236.2s left | - |
| 5m | 2-05-0055z | Up at 0.34 | -10.63 | 19h ET | alert 0.35 cap 0.39 | 207.4s left | - |
| 5m | 2-05-0100z | Up at 0.47 | -10.50 | 20h ET | alert 0.37 cap 0.47 | 207.1s left | - |
| 5m | 2-05-1015z | Up at 0.47 | -10.50 | 05h ET | alert 0.4 cap 0.47 | 208.0s left | - |
| 5m | 2-05-1040z | Up at 0.39 | -10.58 | 05h ET | alert 0.35 cap 0.45 | 237.9s left | - |
| 5m | 2-05-2105z | Up at 0.46 | -10.51 | 16h ET | alert 0.43 cap 0.49 | 235.7s left | - |
| 5m | 2-06-2240z | Down at 0.3 | -10.66 | 17h ET | alert 0.37 cap 0.42 | 236.6s left | - |
| 5m | 2-07-0505z | Down at 0.33 | -10.64 | 00h ET | alert 0.41 cap 0.45 | 208.4s left | - |
| 5m | 2-07-0820z | Down at 0.58 | -10.40 | 03h ET | alert 0.53 cap 0.63 | 237.5s left | - |
| 5m | 2-07-1710z | Up at 0.28 | -10.68 | 12h ET | alert 0.4 cap 0.47 | 236.5s left | - |
| 5m | 2-08-0005z | Down at 0.51 | -10.47 | 19h ET | alert 0.54 cap 0.61 | 236.2s left | - |
| 5m | 2-08-0115z | Up at 0.44 | -10.53 | 20h ET | alert 0.37 cap 0.44 | 238.3s left | - |
| 5m | 2-08-0520z | Up at 0.51 | -10.47 | 00h ET | alert 0.43 cap 0.54 | 237.4s left | - |
| 5m | 2-08-0710z | Up at 0.31 | -10.66 | 02h ET | alert 0.44 cap 0.49 | 207.9s left | - |
| 5m | 2-08-1035z | Down at 0.36 | -10.61 | 05h ET | alert 0.47 cap 0.52 | 237.4s left | - |
| 5m | 2-08-1050z | Down at 0.28 | -10.68 | 05h ET | alert 0.37 cap 0.42 | 237.7s left | - |
| 5m | 2-08-1540z | Up at 0.39 | -10.58 | 10h ET | alert 0.38 cap 0.43 | 237.1s left | - |
| 5m | 2-08-1840z | Down at 0.41 | -10.56 | 13h ET | alert 0.36 cap 0.44 | 237.8s left | - |
| 5m | 2-09-0050z | Up at 0.4 | -10.57 | 19h ET | alert 0.4 cap 0.5 | 206.7s left | - |
| 5m | 2-09-0210z | Up at 0.44 | -10.53 | 21h ET | alert 0.39 cap 0.47 | 236.5s left | - |
| 5m | 2-09-1720z | Up at 0.47 | -10.50 | 12h ET | alert 0.39 cap 0.5 | 238.1s left | - |
| 5m | 2-09-1815z | Up at 0.19 | -10.77 | 13h ET | alert 0.36 cap 0.41 | 237.8s left | - |
| 5m | 2-09-2145z | Up at 0.25 | -10.71 | 16h ET | alert 0.35 cap 0.4 | 206.4s left | - |
| 5m | 2-10-0115z | Up at 0.34 | -10.63 | 20h ET | alert 0.35 cap 0.39 | 236.9s left | - |
| 5m | 2-10-0215z | Down at 0.59 | -10.39 | 21h ET | alert 0.53 cap 0.6 | 237.3s left | - |
| 5m | 2-10-1630z | Down at 0.44 | -10.53 | 11h ET | alert 0.37 cap 0.45 | 235.5s left | - |
| 5m | 2-10-2200z | Down at 0.37 | -10.60 | 17h ET | alert 0.38 cap 0.49 | 207.5s left | - |
| 5m | 2-11-0415z | Up at 0.4 | -10.57 | 23h ET | alert 0.51 cap 0.57 | 207.1s left | - |
| 5m | 2-11-2135z | Up at 0.29 | -10.67 | 16h ET | alert 0.37 cap 0.42 | 207.3s left | - |
| 5m | 2-12-0305z | Up at 0.61 | -10.37 | 22h ET | alert 0.62 cap 0.7 | 208.1s left | - |
| 5m | 2-12-0555z | Up at 0.43 | -10.54 | 00h ET | alert 0.38 cap 0.45 | 237.7s left | - |
| 5m | 2-12-0745z | Up at 0.33 | -10.64 | 02h ET | alert 0.38 cap 0.48 | 237.0s left | - |
| 5m | 2-12-0900z | Down at 0.32 | -10.65 | 04h ET | alert 0.59 cap 0.64 | 206.9s left | - |
| 5m | 2-12-1345z | Up at 0.47 | -10.50 | 08h ET | alert 0.43 cap 0.48 | 237.5s left | - |
| 5m | 2-12-1840z | Up at 0.3 | -10.66 | 13h ET | alert 0.36 cap 0.42 | 236.6s left | - |
| 5m | 2-13-0320z | Up at 0.47 | -10.50 | 22h ET | alert 0.39 cap 0.49 | 236.6s left | - |
| 5m | 2-13-1215z | Down at 0.32 | -10.65 | 07h ET | alert 0.35 cap 0.44 | 236.9s left | - |
| 5m | 2-13-1935z | Up at 0.19 | -10.77 | 14h ET | alert 0.4 cap 0.45 | 207.3s left | - |
| 5m | 2-14-0300z | Up at 0.37 | -10.60 | 22h ET | alert 0.38 cap 0.43 | 236.9s left | - |
| 5m | 2-14-0505z | Down at 0.37 | -10.60 | 00h ET | alert 0.39 cap 0.44 | 237.5s left | - |
| 5m | 2-14-0530z | Up at 0.33 | -10.64 | 00h ET | alert 0.46 cap 0.54 | 207.3s left | - |
| 5m | 2-14-0545z | Up at 0.44 | -10.53 | 00h ET | alert 0.43 cap 0.47 | 238.0s left | - |
| 5m | 2-15-0350z | Down at 0.32 | -10.65 | 22h ET | alert 0.36 cap 0.41 | 236.4s left | - |
| 5m | 2-15-0920z | Up at 0.45 | -10.52 | 04h ET | alert 0.42 cap 0.49 | 206.8s left | - |
| 5m | 2-16-0125z | Up at 0.38 | -10.59 | 20h ET | alert 0.38 cap 0.42 | 237.2s left | - |
| 5m | 2-16-0340z | Up at 0.4 | -10.57 | 22h ET | alert 0.36 cap 0.48 | 207.5s left | - |
| 5m | 2-16-0750z | Down at 0.2 | -10.76 | 02h ET | alert 0.35 cap 0.39 | 237.6s left | - |
| 5m | 2-16-1910z | Down at 0.38 | -10.59 | 14h ET | alert 0.36 cap 0.45 | 237.7s left | - |
| 5m | 2-16-2235z | Up at 0.4 | -10.57 | 17h ET | alert 0.42 cap 0.46 | 207.4s left | - |
| 5m | 2-16-2240z | Up at 0.34 | -10.63 | 17h ET | alert 0.46 cap 0.53 | 237.7s left | - |
| 5m | 2-17-0230z | Up at 0.38 | -10.59 | 21h ET | alert 0.4 cap 0.45 | 206.4s left | - |
| 5m | 2-17-0435z | Down at 0.37 | -10.60 | 23h ET | alert 0.36 cap 0.4 | 238.3s left | - |
| 5m | 2-17-1355z | Up at 0.38 | -10.59 | 08h ET | alert 0.36 cap 0.43 | 208.4s left | - |
| 5m | 2-17-1715z | Down at 0.5 | -10.47 | 12h ET | alert 0.43 cap 0.53 | 236.6s left | - |
| 5m | 2-18-0005z | Down at 0.4 | -10.57 | 19h ET | alert 0.42 cap 0.47 | 207.6s left | - |
| 5m | 2-18-0235z | Down at 0.54 | -10.44 | 21h ET | alert 0.48 cap 0.54 | 236.8s left | - |
| 5m | 2-18-1225z | Up at 0.44 | -10.53 | 07h ET | alert 0.37 cap 0.44 | 236.6s left | - |
| 5m | 2-18-1605z | Up at 0.27 | -10.69 | 11h ET | alert 0.38 cap 0.43 | 208.2s left | - |
| 5m | 2-18-2205z | Up at 0.35 | -10.62 | 17h ET | alert 0.36 cap 0.46 | 236.7s left | - |
| 5m | 2-19-0735z | Up at 0.49 | -10.48 | 02h ET | alert 0.48 cap 0.53 | 237.5s left | - |
| 5m | 2-19-0955z | Down at 0.48 | -10.49 | 04h ET | alert 0.36 cap 0.48 | 237.9s left | - |
| 5m | 2-19-1830z | Down at 0.31 | -10.66 | 13h ET | alert 0.38 cap 0.43 | 206.3s left | - |
| 5m | 2-19-2235z | Up at 0.46 | -10.51 | 17h ET | alert 0.5 cap 0.57 | 208.4s left | - |
| 5m | 2-19-2335z | Up at 0.46 | -10.51 | 18h ET | alert 0.43 cap 0.49 | 237.6s left | - |
| 5m | 2-20-0335z | Up at 0.37 | -10.60 | 22h ET | alert 0.43 cap 0.52 | 237.5s left | - |
| 5m | 2-20-0515z | Up at 0.44 | -10.53 | 00h ET | alert 0.44 cap 0.53 | 236.7s left | - |
| 5m | 2-20-1415z | Up at 0.62 | -10.36 | 09h ET | alert 0.6 cap 0.68 | 237.6s left | - |
| 5m | 2-20-1935z | Up at 0.66 | -10.32 | 14h ET | alert 0.59 cap 0.66 | 206.5s left | - |
| 5m | 2-21-0235z | Up at 0.34 | -10.63 | 21h ET | alert 0.35 cap 0.4 | 238.3s left | - |
| 5m | 2-21-0705z | Up at 0.41 | -10.56 | 02h ET | alert 0.45 cap 0.5 | 237.4s left | - |
| 5m | 2-21-0925z | Up at 0.53 | -10.45 | 04h ET | alert 0.46 cap 0.53 | 237.8s left | - |
| 5m | 2-21-1835z | Up at 0.42 | -10.55 | 13h ET | alert 0.4 cap 0.45 | 206.8s left | - |
| 5m | 2-21-2105z | Down at 0.3 | -10.66 | 16h ET | alert 0.35 cap 0.39 | 236.6s left | - |
| 5m | 2-21-2150z | Down at 0.54 | -10.44 | 16h ET | alert 0.51 cap 0.55 | 237.2s left | - |
| 5m | 2-22-0010z | Up at 0.37 | -10.60 | 19h ET | alert 0.36 cap 0.4 | 237.5s left | - |
| 5m | 2-22-0220z | Down at 0.46 | -10.51 | 21h ET | alert 0.43 cap 0.54 | 236.6s left | - |
| 5m | 2-22-0355z | Up at 0.47 | -10.50 | 22h ET | alert 0.46 cap 0.5 | 237.9s left | - |
| 5m | 2-22-0500z | Up at 0.48 | -10.49 | 00h ET | alert 0.43 cap 0.48 | 237.4s left | - |
| 5m | 2-22-0505z | Down at 0.41 | -10.56 | 00h ET | alert 0.37 cap 0.44 | 206.8s left | - |
| 5m | 2-22-1015z | Up at 0.19 | -10.77 | 05h ET | alert 0.38 cap 0.51 | 237.3s left | - |
| 5m | 2-22-1150z | Up at 0.48 | -10.49 | 06h ET | alert 0.49 cap 0.54 | 206.6s left | - |
| 5m | 2-23-0315z | Up at 0.63 | -10.35 | 22h ET | alert 0.64 cap 0.69 | 237.9s left | - |
| 5m | 2-23-0640z | Down at 0.33 | -10.64 | 01h ET | alert 0.42 cap 0.49 | 208.0s left | - |
| 5m | 2-23-1535z | Down at 0.41 | -10.56 | 10h ET | alert 0.45 cap 0.49 | 236.5s left | - |
| 5m | 2-23-2015z | Down at 0.57 | -10.41 | 15h ET | alert 0.5 cap 0.58 | 207.9s left | - |
| 5m | 2-23-2020z | Down at 0.44 | -10.53 | 15h ET | alert 0.41 cap 0.48 | 238.0s left | - |
| 5m | 2-24-0245z | Down at 0.34 | -10.63 | 21h ET | alert 0.4 cap 0.45 | 207.5s left | - |
| 5m | 2-24-0435z | Down at 0.69 | -10.29 | 23h ET | alert 0.69 cap 0.76 | 236.7s left | - |
| 5m | 2-24-1505z | Down at 0.41 | -10.56 | 10h ET | alert 0.41 cap 0.45 | 237.8s left | - |
| 5m | 2-24-2330z | Down at 0.55 | -10.43 | 18h ET | alert 0.51 cap 0.58 | 207.9s left | - |
| 5m | 2-25-0135z | Down at 0.54 | -10.44 | 20h ET | alert 0.5 cap 0.55 | 236.7s left | - |
| 5m | 2-25-0200z | Up at 0.51 | -10.47 | 21h ET | alert 0.46 cap 0.51 | 237.0s left | - |
| 5m | 2-25-0545z | Up at 0.7 | -10.29 | 00h ET | alert 0.67 cap 0.76 | 206.4s left | - |
| 5m | 2-26-0700z | Up at 0.69 | -10.29 | 02h ET | alert 0.66 cap 0.78 | 236.9s left | - |
| 5m | 2-26-1110z | Up at 0.45 | -10.52 | 06h ET | alert 0.36 cap 0.47 | 237.0s left | - |
| 5m | 2-26-1635z | Up at 0.47 | -10.50 | 11h ET | alert 0.48 cap 0.53 | 207.0s left | - |
| 5m | 2-26-2055z | Up at 0.32 | -10.65 | 15h ET | alert 0.54 cap 0.62 | 237.7s left | - |
| 5m | 2-27-0150z | Up at 0.58 | -10.40 | 20h ET | alert 0.5 cap 0.63 | 208.2s left | - |
| 5m | 2-27-0450z | Up at 0.51 | -10.47 | 23h ET | alert 0.61 cap 0.71 | 207.3s left | - |
| 5m | 2-27-0940z | Down at 0.29 | -10.67 | 04h ET | alert 0.4 cap 0.45 | 206.2s left | - |
| 5m | 2-27-1020z | Up at 0.23 | -10.73 | 05h ET | alert 0.46 cap 0.58 | 208.3s left | - |
| 5m | 2-28-0530z | Up at 0.38 | -10.59 | 00h ET | alert 0.4 cap 0.45 | 237.6s left | - |
| 5m | 2-28-1915z | Down at 0.23 | -10.73 | 14h ET | alert 0.35 cap 0.42 | 236.4s left | - |
| 5m | 2-28-2100z | Down at 0.37 | -10.60 | 16h ET | alert 0.37 cap 0.42 | 236.5s left | - |
| 5m | 2-29-0145z | Down at 0.4 | -10.57 | 20h ET | alert 0.36 cap 0.41 | 208.0s left | - |
| 5m | 2-29-1050z | Down at 0.43 | -10.54 | 05h ET | alert 0.43 cap 0.52 | 208.4s left | - |
| 5m | 2-29-1205z | Down at 0.48 | -10.49 | 07h ET | alert 0.46 cap 0.5 | 206.7s left | - |
| 5m | 2-29-1640z | Down at 0.62 | -10.36 | 11h ET | alert 0.57 cap 0.62 | 207.6s left | - |
| 5m | 2-29-2150z | Down at 0.59 | -10.39 | 16h ET | alert 0.56 cap 0.6 | 207.4s left | - |
| 5m | 2-30-0325z | Up at 0.33 | -10.64 | 22h ET | alert 0.44 cap 0.51 | 207.5s left | - |
| 5m | 2-30-0815z | Down at 0.27 | -10.69 | 03h ET | alert 0.36 cap 0.42 | 208.2s left | - |
| 5m | 2-30-0910z | Up at 0.3 | -10.66 | 04h ET | alert 0.35 cap 0.43 | 237.5s left | - |
| 5m | 2-30-1450z | Down at 0.28 | -10.68 | 09h ET | alert 0.38 cap 0.45 | 237.8s left | - |
| 5m | 2-30-2350z | Up at 0.34 | -10.63 | 18h ET | alert 0.37 cap 0.43 | 207.2s left | - |
| 5m | 2-31-0340z | Up at 0.66 | -10.32 | 22h ET | alert 0.62 cap 0.66 | 207.3s left | - |
| 5m | 2-31-1805z | Down at 0.46 | -10.51 | 13h ET | alert 0.5 cap 0.55 | 238.3s left | - |
| 5m | 2-31-2330z | Down at 0.36 | -10.61 | 18h ET | alert 0.39 cap 0.49 | 236.9s left | - |
| 5m | 1-01-0000z | Down at 0.48 | -10.49 | 19h ET | alert 0.5 cap 0.59 | 236.6s left | - |
| 5m | 1-01-0005z | Down at 0.45 | -10.52 | 19h ET | alert 0.7 cap 0.74 | 238.2s left | - |
| 5m | 1-01-0025z | Down at 0.39 | -10.58 | 19h ET | alert 0.38 cap 0.49 | 238.2s left | - |
| 5m | 1-01-0055z | Down at 0.37 | -10.60 | 19h ET | alert 0.36 cap 0.45 | 238.0s left | - |
| 5m | 1-01-0235z | Down at 0.22 | -10.74 | 21h ET | alert 0.4 cap 0.47 | 237.5s left | - |
| 5m | 1-01-0550z | Down at 0.41 | -10.56 | 00h ET | alert 0.35 cap 0.48 | 207.0s left | - |
| 5m | 1-01-0615z | Down at 0.58 | -10.40 | 01h ET | alert 0.52 cap 0.61 | 236.1s left | - |
| 5m | 1-02-0150z | Up at 0.34 | -10.63 | 20h ET | alert 0.4 cap 0.47 | 238.0s left | - |
| 5m | 1-02-0445z | Up at 0.45 | -10.52 | 23h ET | alert 0.45 cap 0.55 | 238.0s left | - |

## Oracle

Expected P&L per posted order at the live win rate (80%): +0.10
…at the historical AGREE win rate (78.1%): **-0.11**
…with the 0.0175 maker fee at the live rate: +0.07
Win probability needed to break even with this price mix and these fill rates: **79.0%**
If the true win rate were the historical 78.1%, the frozen 100-fill screen (+3 points) would still PASS in 71% of 2,000 simulations: the screen is a first look, not proof.
Assumes the observed fill rates (when right / when wrong) and price mix stay the same.

## Chronos

Maker windows logged 589 of ~589 in its span · coverage gaps over 22 min: 0
5m settled rounds recorded 10127 · gaps over 7.5 min: 576 (longest 2.1 h)
5m ticket versions in the experiment: {'v19': 99, 'v20': 6, 'v21': 1144}
Provenance: 5m prices = Polymarket US gateway (/bbo, /book fallback) · 5m winners = Polymarket US settlementPx · BTC = Coinbase · maker quotes = Kalshi /markets list · maker fills = Kalshi public trades · 15m history = Kalshi candles (Phase 1).

## Mirror

| | Kalshi KXBTC15M | Polymarket US BTC 15m / 5m |
|---|---|---|
| Taker fee | round-up of 0.07 x C x P x (1-P) | feeCoefficient x P x (1-P) per share (5m bot assumes 0.095) |
| Maker fee | only on listed series (0.0175); this series reads 'quadratic' (none) | not modelled (taker-only tests) |
| Settlement | BRTI 60s average | BRTI 60s average |
| Settlement agreement (Phase 1) | 696/696 windows identical | |
Matched events on two venues are the same event, not independent evidence.
Live snapshots at the maker decision time: 448 · Polymarket US quote found: 403 · missing {'event_none': 45}
Same moment: the two reads are at most 0.07s apart.
Maker's chosen side, ask on both venues: 143 pairs · Polymarket minus Kalshi: median +0.0c, mean -0.2c · Polymarket cheaper 66, same 20, Kalshi cheaper 57 · gaps of 5c or more: 28
Quoted prices before fees. Small sample: descriptive only, no PASS/FAIL rule.
Polymarket US feeCoefficient seen live: 15m [0.11] · 5m [0.11] (the 5m bot scores with 0.095)

## Overwatch (+ Mechanic)

No health flags.
Workflows active in the last 24h: 5 · runs 48 · failed 0
5m tickets data: last update 0.2 h ago (limit 6 h)
vault: last update 0.1 h ago (limit 6 h)
Relay: 17 requests tracked, 0 cards waiting for Discord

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
