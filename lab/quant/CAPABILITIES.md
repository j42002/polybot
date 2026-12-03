# Vibe-Trading audit: capability and security matrix

- **Upstream:** https://github.com/HKUDS/Vibe-Trading
- **Pinned commit:** `7ee39fc034287a390dc6e5da4b6095f779660f2b` (merge of release v0.1.20, 2026-12-02; 4,363 commits). MIT license, plus a NOTICE that bundles Qlib feature definitions (Apache-2.0) and reimplements published alpha formulas.
- **Method:** static reading only. The clone went into an isolated directory with git hooks disabled. **No upstream code was installed, imported from its package or executed**, apart from the two pure-math files listed under "Vendored" below, which were imported only after review.
- **Size:** 2,625 Python files, a React frontend, a desktop app and a Docker setup.

## What it is

A natural-language "finance research agent": LangChain/LangGraph LLM agents (OpenAI-compatible or Anthropic keys) over a large toolset. It includes:
- 17 backtest engines for equities, futures, forex, crypto and options;
- factor zoos (Alpha101, GTJA191, Qlib158);
- a quant math library;
- a research-goal and hypothesis registry;
- scheduled research;
- an MCP server with 78 tools;
- messaging channels (email, websocket, QQ/NapCat);
- broker connectors for 20 brokers and exchanges, with a "mandate"-gated live-order path.

## Dependencies (from `requirements-lock.txt`, 201 pins)

Notable pins:
- langchain 1.4.3, langgraph 1.2.18, fastmcp 3.4.11, mcp 1.30.0
- ccxt 4.5.91 (exchange trading library)
- akshare 1.19.1, tushare 1.4.29, yfinance 1.7.0 (market data over the network)
- duckdb 1.5.6, weasyprint 70.0
- numpy 2.4.6, pandas 2.3.3, scipy 1.17.1

Upstream documents security floors for several CVEs. **No dependency audit tool was run:** OSV/pip-audit need network access this lab does not grant. The vendored subset needs only numpy, pandas and scipy.

## Network and telemetry found (static)

- PyPI version check: `src/update.py`, `pypi.org/pypi/vibe-trading-ai/json`.
- LLM provider calls.
- Market-data vendors: Yahoo, akshare, tushare, ccxt.
- International Polymarket Gamma and CLOB, read-only (`src/tools/prediction_market_tool.py`).
- Web search (`ddgs`), `read_url`.
- Email, websocket and NapCat channels.
- Broker APIs.
- `opentelemetry-api` is a dependency, but **no exporter, analytics or crash-reporting SDK was found** (searched for posthog, sentry, mixpanel, segment, amplitude and otel exporters).

## Credentials

- LLM keys (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`) and per-broker OAuth/keys. IBKR OAuth is documented in `pyproject.toml`.
- The broker connectors (`src/trading/connectors/*`) hold or request account credentials.
- **Polybot gives none of these to anything.**

## Order-capable components (identified; none imported)

- `src/trading/service.py` and connectors: alpaca, binance, dhan, etoro, futu, ibkr, kis, longbridge, mstock, mt5, okx, openalgo, robinhood, scalable, shoonya, tiger, toss, trading212, upbit, zerodha. They contain create/place/submit/cancel order functions.
- `src/live/order_guard.py` (`LiveOrderGuardTool`): a mandate, kill-switch and daily-count gate in front of broker WRITE tools. It still forwards real orders when its checks allow.
- MCP read-only trading tools (`trading_account`, `trading_positions`, `trading_orders`, `trading_quote`, `trading_history`) use broker credentials. Upstream states that no order tool is surfaced over MCP. That is reassuring but irrelevant: Polybot runs none of it.

## Polymarket compatibility

- Upstream reads the **international** Polymarket only (Gamma and CLOB). That venue is closed to US residents, and it is not Polymarket US, Polybot's venue: different API (`gateway.polymarket.us`), different fees (live 0.11) and different markets.
- **None of the 17 engines models a binary contract that settles at $0/$1 against a reference price.** See `ARCHITECTURE.md` §Prediction-market compatibility.

## Capability matrix

| Component (upstream path) | Classification | Why |
|---|---|---|
| `agent/src/quantlib/multipletesting.py` (deflated/probabilistic Sharpe, Benjamini-Hochberg, PBO/CSCV) | **APPROVED FOR OFFLINE EVALUATION, conditionally**: trusted offline execution only, inside the guard, hash-pinned | Pure numpy/pandas/scipy; no I/O, network, subprocess, eval/exec or pickle; MIT |
| `agent/src/quantlib/crossvalidation.py` (purged/embargoed K-fold, purged walk-forward, CPCV, boundary-leakage audit) | **APPROVED FOR OFFLINE EVALUATION, conditionally**: same conditions | Same as above |
| Other `quantlib` modules (performance, risk, var_backtest, microstructure, impact, timeseries) | **REQUIRES MODIFICATION** | Import upstream `src.entities` and other internals; would need extraction and review one file at a time |
| `backtest/` metrics, validation, signal_timing, run_card | **REQUIRES MODIFICATION** | Built for portfolio and price-bar returns; useful ideas, coupled to upstream models |
| `src/hypotheses`, `src/research_artifacts`, `src/research_lab`, `src/governance/ledger.py` | **REQUIRES MODIFICATION** | Overlaps Polybot's registry and backlog; design reference only (do not run a second status system) |
| `src/tools/paper_trade/*` (CN-A/5m paper engine) | **INCOMPATIBLE** | Equity lot, session and corporate-action rules; no binary settlement |
| 17 backtest engines (`backtest/engines/*`) | **INCOMPATIBLE** | No binary contract, expiry-to-$1/$0 or reference-price settlement |
| `src/tools/prediction_market_tool.py` | **INCOMPATIBLE** | International Polymarket only; network |
| Factor zoos (Alpha101, GTJA191, Qlib158) | **INCOMPATIBLE** | Cross-sectional equity factors; and a large search space breeds multiple-testing risk |
| LLM agents, swarm, CLI, API server, frontend, desktop, pixel-office | **REQUIRES OWNER APPROVAL** | Need paid or keyed LLM access, servers and network; outside the $0 rule |
| `src/scheduled_research`, `src/scheduling` | **REQUIRES OWNER APPROVAL** | New schedules |
| Channels (email, websocket, NapCat), `update.py`, data gateway, data loaders (yfinance, akshare, tushare, ccxt market data) | **REQUIRES OWNER APPROVAL** | New network and data collection |
| MCP server (78 tools incl. `write_file`, `read_url`, `web_search`, `trading_*`) | **PROHIBITED** in Polybot | File writes, network, broker-credential reads |
| `src/trading/*`, all broker connectors, `src/live/*` (order guard, mandate, halt, runtime), `ccxt` trading | **PROHIBITED** | Real-order capability and credentials |
| `shadow_account` (broker-statement ingestion) | **PROHIBITED** | Ingests the person's broker account data |

## Security controls in Polybot Quant Lab (tested: `tests/test_quant_lab.py`)

| Control | Mechanism | Test |
|---|---|---|
| No network during research | sandbox replaces socket connect, create_connection and getaddrinfo with refusals | `test_unauthorized_network_is_rejected_and_restored` |
| Broker / LLM / HTTP packages unreachable | import blocker + hides already-loaded modules | `test_broker_and_network_packages_cannot_be_imported` |
| No subprocess, no stray writes | subprocess and os.system refused; writes only to `lab/quant/experiments` | `test_subprocess_and_stray_writes_are_blocked` |
| Datasets fail closed | allowlist of committed Polybot files | `test_unapproved_dataset_fails_closed`, `test_missing_data_records_untested` |
| No order path in lab code | order-pattern scan of every lab file, vendored files included | `test_research_code_contains_no_order_path` |
| Vendored code is exactly upstream | sha256 pinned in `PROVENANCE.json` | `test_vendored_files_match_pinned_upstream` |
| Frozen experiments untouched | sha256 of frozen files before and after a study run; plus the existing fee freeze test | `test_results_reproducible_and_frozen_files_untouched`, `tests/test_fees.py` |

**Execution policy (after QC round 1):**
- `security/sandbox.py` is an in-process guard, **not** OS-level isolation.
- It therefore runs only trusted, reviewed code: every `.py` under `lab/quant` must match `security/TRUSTED_CODE.json`, or entry is refused. There is no bypass option.
- Studies **must** start through `run_study.py`: official records are refused otherwise. It launches a fresh isolated interpreter with an allowlisted, credential-free environment **before** importing research code. The in-sandbox scrub is a second layer.
- This remains an accident-prevention guard, **not a security boundary for untrusted software**.
- Secret-looking environment variables are removed for the duration, so research runs credential-free. Inputs are committed data only.
- Upstream code that is not vendored is never run.
- Real isolation (a separate container with no network and no credentials) is the next step if the lab ever runs code that has not been reviewed. Until then, it doesn't run such code.

**Upstream hashes re-verified:** the two vendored files equal `git show 7ee39fc:agent/src/quantlib/{multipletesting,crossvalidation}.py` in a fresh clone. See the QC packet.
