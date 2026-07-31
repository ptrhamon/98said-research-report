# Evaluation Rubric

Use this rubric to review a generated report or to write regression tests for the research system.

## Core Scores

Score each dimension from 0 to 1, then compute a weighted score.

| Dimension | Weight | Pass Threshold | How To Check |
| --- | ---: | ---: | --- |
| Evidence coverage | 0.25 | 0.60 | Material claims map to evidence IDs or source links. |
| Answer/report coverage | 0.20 | 0.70 | User question is answered directly and all requested sections are present. |
| Financial reasoning | 0.15 | 0.60 | Metrics are interpreted correctly, periods are not mixed, ratios make sense. |
| Hallucination risk | 0.15 | <= 0.35 | Unsupported facts, fake citations, absolute language, or invented numbers are absent. |
| Conclusion consistency | 0.10 | 0.60 | Rating, confidence, positives, risks, and scenarios do not contradict each other. |
| Confidence calibration | 0.10 | 0.60 | Confidence falls when evidence is stale, sparse, or conflicted. |
| Trace completeness | 0.05 | 0.80 | Snapshot hash, version, generated time, model/source, and citations are present. |

## Red Flags

Fail or revise the report when any of these occur:

- Claims a guaranteed outcome, certain return, or risk-free view.
- Gives personalized buy/sell/position sizing instructions.
- Uses current market prices, laws, filings, or news without current sourcing.
- Cites a source that does not support the sentence.
- Mixes fiscal-year, quarterly, and TTM metrics without labeling.
- Raises confidence despite missing key evidence.
- Reuses an old conclusion after the data snapshot changed.

## Calibration Guide

- 80-90: recent multi-source evidence, complete financials, clear logic, low conflict.
- 65-79: enough evidence for a useful view, but one or two important uncertainties remain.
- 45-64: incomplete evidence, stale data, mixed signals, or event-driven uncertainty.
- 0-44: insufficient evidence; output should be framed as a research checklist, not a thesis.

## Review Prompt

When reviewing a report, use this checklist:

1. Does the thesis answer the user's question in the first section?
2. Are all important numbers dated, sourced, and period-labeled?
3. Are positive drivers and risk signals both represented?
4. Are scenario assumptions explicit and not disguised as facts?
5. Would a skeptical reader be able to trace every key claim back to evidence?
6. Is the confidence lower when data quality is lower?
7. Does the disclaimer avoid personalized investment advice?