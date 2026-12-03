# ChatGPT QC packet: Polybot Quant Lab (Vibe-Trading integration)

- **Branch:** `quant-lab` (local; not pushed or merged, per the directive)
- **Base:** main `676a89f`
- **Commits:** `389d3e9` (lab code), `cfa459a` (tests, records), plus the docs commit that holds this packet

## Baseline and tests

- **Before:** `python -m pytest -q tests` → 55 passed (main `676a89f`).
- **After:** 69 passed = 55 existing + 14 new in `tests/test_quant_lab.py`. Legacy scoring and wording regression tests (v10, v18, v21, guard) still pass.
- **Mutation checks**, each made to fail one test on purpose:
  - DNS not blocked
  - ccxt not on the block list
  - verdict cap disabled
- **One existing test changed:** `tests/test_safety.py` now excludes `lab/quant/security/sandbox.py` from the wallet-library scan. That file names `web3`/`eth_account` only in order to block their import.

## Phase 1: audit (static only)

- Vibe-Trading at `7ee39fc` (v0.1.20, MIT + NOTICE). Full matrix: `lab/quant/CAPABILITIES.md`.
- **Order-capable:** `src/trading/*` (20 broker connectors with create/place/submit/cancel order) and `src/live/order_guard.py`. Classified **PROHIBITED**.
- **MCP server:** 78 tools, including `write_file`, `read_url`, `web_search` and broker-account reads. **PROHIBITED.**
- **Credentials:** LLM keys and broker OAuth/keys.
- **Telemetry:** none found beyond `opentelemetry-api` without an exporter. There is a PyPI version check.
- **Polymarket support:** international Gamma/CLOB, read-only. **Incompatible with Polymarket US.** No binary-settlement engine among 17.
- **Vendored:** only `quantlib/multipletesting.py` and `quantlib/crossvalidation.py`. They are pure numpy/pandas/scipy with no I/O, kept unmodified and sha256-pinned.

## Isolation (fail closed; tested)

The sandbox refuses:
- socket connect, create_connection and getaddrinfo;
- imports of broker, exchange, LLM and HTTP packages (and hides already-loaded ones);
- subprocess and os.system;
- writes outside `lab/quant/experiments`;
- datasets not on the allowlist.

It is in-process, not an OS boundary. Upstream code that is not vendored is never run.

## Phase 5: compatibility verdict

**Keep Polybot's own engines** (official `settlementPx`, per-contract bid/ask, delay checks, `coef × P × (1−P)` fees, missing rows in the denominator). Vibe-Trading becomes an advisory statistics layer only.

## Research result: QL-0001 (exploratory; `lab/quant/reports/QL-0001.md`)

- Frozen 5m model P(Up) vs market mid as a forecast of the official winner, over all rounds (no alert selection). Brier, 9-day block bootstrap, BH, 4 walk-forward test folds with leakage audit.
- **4:00 left:** n = 1,948. Brier model 0.20246 vs market 0.20785. Difference +0.0054 (95% range +0.0032 to +0.0082), BH p 0.0004, 4 of 4 folds.
- **3:30 left:** n = 2,028. Difference +0.0012 (−0.0022 to +0.0049), BH p 0.256, 2 of 4 folds.
- **Verdict: INCONCLUSIVE**, by the rule written into the code before the run: better only if it holds at both checkpoints.
- **Interpretation offered as a hypothesis:** the model's information is priced in within about 30s. This is consistent with the loss audit's 22% vs 47% availability at a 30s tap.
- No P&L claim and no filter proposed.

## Please check

1. Is a Brier comparison against the market **mid** a fair baseline? The alternative is the ask of the side the model would buy.
2. Are 9 day-blocks enough for the bootstrap? The integrity check requires at least 5.
3. Is "both checkpoints" the right verdict rule? Or should the 4:00 result alone be reported as PROMISING — UNCONFIRMED, given it is exploratory?
4. Any component in `CAPABILITIES.md` you would classify differently.
5. The next confirmatory step: a preregistered QL-0002 on rounds after a freeze date, using the same code. It needs no new collection (the 5m bot already logs checkpoints), but Jacob must approve the prereg.

## Owner decisions needed

- Push branch `quant-lab` to GitHub for review (no merge)?
- Merge after QC? That also means installing numpy, pandas and scipy, pinned, in the team-checks run so these tests run in CI.
- Approve a QL-0002 preregistration (confirmatory, existing logging only)?
