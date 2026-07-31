# Workflow And Storage

This is the lightweight system design distilled from FinSight-AI.

## Stages

Model a research run as recoverable stages:

1. `CREATED`: target, scope, and idempotency key are set.
2. `INGESTING_DATA`: collect filings, market data, financials, transcripts, news, and user documents.
3. `METRIC_CALCULATING`: compute metrics and normalize periods.
4. `DOCUMENT_INDEXING`: chunk evidence with section metadata and stable IDs.
5. `INTELLIGENCE_BUILDING`: build timeline events, company profile, sector context, and lightweight graph relations.
6. `AI_ANALYZING`: generate structured report and narrative.
7. `VALIDATING`: run schema, citation, confidence, and hallucination checks.
8. `SUCCEEDED`, `FAILED`, `RECOVERING`, `DEAD_LETTER`: expose operational state.

For a personal system, a local directory per run is enough:

```text
research-runs/
  2026-07-04_600519_maotai/
    inputs/
    evidence.jsonl
    metrics.json
    report.json
    report.md
    trace.json
```

## Idempotency

Use an idempotency key built from target, as-of date, report type, and data-source set:

```text
research:{market}:{symbol-or-slug}:{report-kind}:{as-of-date}
```

If a run with the same key already exists and the `dataSnapshotHash` matches, reuse the report and mark it as a cache hit. If the snapshot changes, create a new `reportVersion`.

## Snapshot Hash

Hash only the data that materially affects conclusions:

- target identity;
- quote price/change/trade date/realtime flag;
- latest financial metrics and periods;
- detected risk signals;
- evidence IDs, titles, sections, source dates, and snippets;
- user-provided assumptions.

Do not hash volatile display-only fields such as chart colors or UI sort order.

## Storage Choices

Personal default:

- Files for raw inputs and Markdown reports.
- JSON/JSONL for evidence, metrics, trace, and report objects.
- SQLite when search, history, or watchlists become inconvenient in files.

Scale-up choices:

- pgvector or a vector database when evidence search becomes central.
- Redis single-flight cache when parallel requests may duplicate expensive reports.
- RabbitMQ or a task queue when ingestion and report generation become long-running background jobs.
- A dashboard only after the file-based workflow proves the report contract.

## Evidence Retrieval

Use hybrid retrieval when possible:

- keyword search for exact financial terms, product names, regulations, and dates;
- vector search for semantic similarity;
- dedupe by document ID and section;
- rerank by overlap with the research question and source freshness.

Evidence snippets should stay short enough to inspect quickly. Keep full documents in `inputs/`.

## Report Versioning

Persist:

- `reportVersion`: monotonically increasing per target.
- `contextHash`: prompt/context fingerprint.
- `dataSnapshotHash`: evidence and data fingerprint.
- `generatedAt`: exact timestamp.
- `model` and `source`: model name and fallback/manual source.
- `citations`: evidence IDs actually used.

Never reuse an old report when the snapshot hash changes.