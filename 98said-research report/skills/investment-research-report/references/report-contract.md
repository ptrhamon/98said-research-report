# Report Contract

Use this contract for formal investment research outputs. It preserves the useful output shape from FinSight-AI while staying general enough for equities, industries, themes, and portfolios.

## Structured JSON

When creating a machine-readable artifact, use this shape:

```json
{
  "target": {
    "type": "company|industry|theme|portfolio|event",
    "name": "",
    "symbol": "",
    "market": "",
    "currency": ""
  },
  "asOf": "YYYY-MM-DDTHH:MM:SS+08:00",
  "reportVersion": 1,
  "dataSnapshotHash": "",
  "contextHash": "",
  "rating": "积极|中性|谨慎|回避|观察",
  "confidence": 0,
  "summary": "",
  "positivePoints": [],
  "riskPoints": [],
  "keyMetrics": [],
  "evidence": [],
  "citations": [],
  "dataGaps": [],
  "watchlistTriggers": [],
  "model": "",
  "source": "manual|web|local-rag|model|hybrid",
  "aiGenerated": true,
  "disclaimer": "仅作信息整理与风险分析，不构成投资建议。"
}
```

Evidence items should be stable and citeable:

```json
{
  "id": "E1",
  "title": "",
  "source": "",
  "url": "",
  "publishedAt": "",
  "section": "",
  "snippet": "",
  "score": 0.0
}
```

Metric items should include period and source:

```json
{
  "code": "ROE",
  "name": "净资产收益率",
  "period": "2025A|2026Q1|TTM",
  "value": 0.12,
  "unit": "ratio|CNY|USD|%",
  "sourceEvidenceId": "E1",
  "interpretation": ""
}
```

## Markdown Report

Use this section order unless the user asks otherwise:

1. Snapshot: target, as-of time, report version, snapshot hash, confidence.
2. Executive Thesis: one paragraph with rating, key reason, and main uncertainty.
3. Evidence Map: table of evidence IDs, source, date, why it matters.
4. Business And Event Context: what changed and what matters now.
5. Financial Health: growth, margins, ROE, cash conversion, leverage, receivables, valuation if available.
6. Positive Drivers: 3 to 5 points tied to evidence.
7. Risk Signals: 3 to 5 points tied to evidence.
8. Scenarios: base/upside/downside, with explicit assumptions.
9. Watchlist Triggers: what to monitor next and what would change the rating.
10. Data Gaps And Caveats: stale data, missing filings, uncertain estimates.
11. Disclaimer: information organization and risk analysis only.

## Rating Guidance

- `积极`: evidence shows improving fundamentals, manageable risk, and no major unresolved data gaps.
- `中性`: positives and risks are balanced, or evidence is mixed.
- `谨慎`: risk signals dominate, financial quality deteriorates, or evidence is stale/insufficient.
- `回避`: severe unresolved risk, governance/accounting concern, or thesis depends on unsupported assumptions.
- `观察`: too little evidence for a directional thesis; use when the right answer is to wait.

Confidence should usually stay below 80 unless evidence is recent, multi-source, and internally consistent. Never raise confidence to hide missing data.

## Citation Rules

- Every material claim needs at least one evidence ID or source link.
- Quotes must be short and compliant; prefer paraphrase.
- Do not invent filings, dates, prices, metrics, or analyst views.
- Separate observed facts from inference.
- Mark stale data explicitly with exact dates.