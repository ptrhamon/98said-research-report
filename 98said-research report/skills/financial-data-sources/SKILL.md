---
name: financial-data-sources
description: Grade, select, and cross-validate financial data sources for investment research — official disclosures, licensed APIs, open-source connectors, ban-risk-aware A-share feeds, and optional keyed APIs (FRED, Alpha Vantage, Twelve Data, Tushare, Finnhub, OpenFIGI, Firecrawl). Use when the user asks 用什么数据源, how to fetch stock/macro/filing data, data source strategy, API-key setup for market data, or cross-source validation.
---

# Financial Data Source Strategy

## Source Grading (Always Label Every Record)

Grade every data record so conclusions can distinguish official evidence from connector data:

| Grade | Meaning | Examples |
| --- | --- | --- |
| `official` | Exchange, regulator, issuer disclosure platform | CNINFO, SSE, SZSE, SEC EDGAR |
| `licensed` | Official or contracted API with clear usage rights | paid/licensed feeds, token-gated APIs |
| `connector` | Open-source connector | AKShare, yfinance, baostock, efinance |
| `manual` | User-uploaded or manually entered evidence | normalized filing JSON |
| `model` | Model-generated inference | **never primary evidence** |

Preference order: `official > licensed > connector > manual > model`.

## Six Optimization Rules

1. **Ban-free direct feeds first** for A-share quotes/K-line: Tencent quote API (`qt.gtimg.cn`) and Tongdaxin/mootdx (TCP) do not ban IPs. Use AKShare as fallback, not default.
2. **US market bootstrap**: yfinance + SEC EDGAR (EDGAR requires a self-identifying User-Agent, no key).
3. **Filings evidence**: CNINFO/SSE/SZSE for A-shares, SEC EDGAR for US — these are the primary evidence sources, not news aggregators.
4. **Cache every raw payload** under the research-run directory so evidence is inspectable and reproducible.
5. **Cross-check important fields** across at least two sources when available; unresolved conflicts on material numbers must be surfaced, not averaged away.
6. **Rate-limit risky sources**: some aggregators (e.g. Eastmoney) apply anti-scraping controls — use them only for data they uniquely provide, wrap calls in a throttled helper with retries/backoff, and keep an alternate source with a different anti-scraping surface as backup.

## Ban-Risk-Aware Backup Mapping

For each primary source, register a backup that lives on a **different anti-scraping surface**, so a ban on the primary never cascades:

- dragon-tiger list (龙虎榜) → exchange official pages
- money flow → alternate quote vendor
- announcements → CNINFO official search
- quotes → Tencent direct / Tongdaxin direct (both ban-free)

## Optional Keyed Connectors

All keys are injected via **environment variables only** — never hardcode keys in code, config, or docs. See the repo-level `docs/SETUP-KEYS.md` and `.env.example` for how to obtain and configure each key.

| Source | Env Variable | Use For | Free Tier |
| --- | --- | --- | --- |
| FRED | `FRED_API_KEY` | US macro (rates, CPI, employment) | Yes |
| Alpha Vantage | `ALPHA_VANTAGE_API_KEY` | Global indices, FX, crypto | Yes (rate-limited) |
| Twelve Data | `TWELVE_DATA_API_KEY` | Global quotes, FX, technical indicators | Yes (rate-limited) |
| Tushare | `TUSHARE_TOKEN` | A-share daily bars, valuation (points-gated) | Yes (points system) |
| Finnhub | `FINNHUB_API_KEY` | US quotes, news, fundamentals | Yes |
| OpenFIGI | `OPENFIGI_API_KEY` | Ticker <-> FIGI mapping | Yes |
| Firecrawl | `FIRECRAWL_API_KEY` | Web page -> Markdown evidence capture | Yes (limited) |
| SEC EDGAR | `SEC_USER_AGENT` (not a key) | US filings; requires self-identifying UA like `"research your-email@example.com"` | Free |

Design principle: the pipeline must **degrade gracefully** when a key is missing — skip that connector, record a data gap, and lower confidence, instead of failing the whole run.

## No-Key Sources (Free-First Defaults)

- **Tencent quote API**: realtime price, PE/PB, market cap, turnover — ban-free.
- **Tongdaxin (mootdx)**: K-line, order book, tick, financial snapshot — ban-free.
- **Sina**: financial statements, K-line.
- **CNINFO / SSE / SZSE**: A-share announcement full-text search and PDFs.
- **SEC EDGAR**: US filings + XBRL company facts (UA required, no key).
- **AKShare / yfinance / baostock**: broad connector-grade fallback.

## Recommended Third-Party Data Skill (A-share Deep Feeds)

For deep A-share coverage without writing connector code yourself, use the
community skill **`a-stock-data`** (author: `simonlin1212`, License: **Apache-2.0**),
which packages 13 A-share sources into a single drop-in `SKILL.md`:

- Repo: <https://github.com/simonlin1212/a-stock-data>
- What it covers: 10 layers / 40+ endpoints — quotes, K-line, F10, filings,
  dragon-tiger, margin trading, industry/company research reports, limit-up
  boards, ETF options, and interactive Q&A — mostly ban-free direct feeds
  (mootdx / Tencent / Sina) with Eastmoney behind a throttled helper.
- Why link, not vendor: it is an independent upstream project. **Do not copy
  its code into this repo.** Install it as a separate skill so the original
  Apache-2.0 attribution and upstream updates are preserved.

If you adopt it, wrap its fetchers behind your own governance layer (evidence
grading + quality gate) exactly like the host framework does — its records are
`connector`-grade and must be cross-checked against official disclosure
(CNINFO / SSE / SZSE) before feeding any conclusion.

## Firecrawl Usage Boundary

Firecrawl (or any web scraper) is a **web evidence collector, not an authoritative market-data source**. Use it for policy pages, exchange pages, company websites, industry association pages, and news pages that should become inspectable Markdown evidence with URL + capture timestamp.

## Local Structured Inputs

When official filings are downloaded/normalized manually, store them as structured JSON per symbol:

```text
research-runs/inputs/<SYMBOL>/
  fundamentals.json   # >=3 annual periods: revenue, netProfit, OCF, assets, liabilities, equity, AR
  valuation.json      # PE, PB, dividend yield, market cap, PE percentile, peers
  industry.json       # sector, demand drivers, pricing/channel/peer signals
  assumptions.json    # explicit user assumptions
```

Every file must carry `sourceUrl` (link or local path to the original filing) so the chain of custody survives.
