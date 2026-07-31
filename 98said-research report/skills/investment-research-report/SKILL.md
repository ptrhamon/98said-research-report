---
name: investment-research-report
description: Build evidence-grounded, reproducible investment research reports (AI研报). Use when the user asks for 投研报告, 股票/公司/行业/主题研究, equity research, evidence-backed financial analysis, watchlist research, valuation/risk reports, report versioning, snapshot hashes, RAG evidence traces, or a reusable research workflow. Works with any agent (Claude Code, Codex, WorkBuddy, Qoder, Cursor, etc.).
---

# Investment Research Report

## Operating Principle

Treat every report as a **reproducible research run**, not a chat answer. Bind conclusions to data, evidence, timestamps, citations, snapshot hashes, and quality checks.

This skill is optimized for a single-user research workflow: prefer local files, SQLite/JSONL, and deterministic scripts first; only recommend Redis, RabbitMQ, pgvector, or a full backend when the user explicitly needs concurrent workers, dashboards, scheduled batches, or persistent retrieval infrastructure.

## Quick Workflow

1. Define the research target: company, ticker, industry, theme, portfolio, event, or question.
2. Establish the as-of date/time and market. For current prices, filings, laws, model releases, or news, fetch current sources before writing.
3. Gather evidence into a table with stable IDs: filings, financial statements, transcripts, research notes, news, market data, and user-provided documents.
4. Build the data snapshot: company facts, quote state, financial metrics, risk signals, evidence snippets, and source timestamps.
5. Calculate or summarize core metrics: revenue growth, net profit growth, gross margin, net margin, ROE, operating cash flow/net profit, debt ratio, receivables/revenue, and comparable valuation if data exists.
6. Detect risk signals before generating the narrative: weak cash earnings, receivable pressure, leverage pressure, profitability deterioration, event risk, governance risk, data staleness, and unsupported claims.
7. Produce a structured report object and a polished Markdown report. Keep conclusions source-grounded; do not provide personalized buy/sell instructions.
8. Attach trace metadata: `dataSnapshotHash`, `contextHash`, `reportVersion`, model/source, generated time, citation list, and open data gaps.
9. Validate the output with `scripts/validate_report_json.py` when a JSON report artifact exists.

## Reference Loading

- Read `references/report-contract.md` before drafting any formal report or report JSON.
- Read `references/workflow-and-storage.md` when building or modifying a reusable research system, app, MCP, database schema, cache, or pipeline.
- Read `references/evaluation-rubric.md` when reviewing report quality, adding tests, or comparing generated reports.

## Output Requirements

Always include:

- thesis/rating label with confidence;
- decisive but hedged summary;
- positive drivers;
- risk points;
- evidence table or citation list;
- data freshness and missing-data notes;
- statement that the work is information organization and risk analysis, not investment advice.

For high-stakes or current market analysis, prefer exact dates and source links. If evidence is weak, lower confidence and say what would change the conclusion.

## Compliance Red Lines

- Never give personalized buy/sell/position-sizing instructions.
- Never claim guaranteed outcomes, certain returns, or risk-free views.
- Never invent filings, dates, prices, metrics, or analyst views.
- Always attach a disclaimer: information organization and risk analysis only, not investment advice.

## Useful Scripts

Both scripts are dependency-free (Python 3.10+ standard library only).

- `scripts/build_snapshot_hash.py`: compute a deterministic SHA-256 snapshot hash over JSON files, documents, or a dossier directory.
- `scripts/validate_report_json.py`: validate the structured report contract and catch missing evidence, citations, confidence, stale metadata, or overconfident language.

Use scripts from the skill directory, for example:

```bash
python scripts/build_snapshot_hash.py path/to/dossier --write path/to/trace.json
python scripts/validate_report_json.py path/to/report.json --strict
```
