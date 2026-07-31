# Quality Review Checklist

Use this checklist when grading a research report or writing regression tests for a research pipeline.

## Review Questions

1. Does the thesis answer the user's question in the first section?
2. Are all important numbers dated, sourced, and period-labeled?
3. Are positive drivers and risk signals both represented?
4. Are scenario assumptions explicit and not disguised as facts?
5. Would a skeptical reader be able to trace every key claim back to evidence?
6. Is the confidence lower when data quality is lower?
7. Does the disclaimer avoid personalized investment advice?
8. Do rating, confidence, positives, risks, and scenarios agree with each other?
9. Is stale data explicitly marked with exact dates?
10. Are observed facts separated from inference?

## Red Flags — Fail Or Revise Immediately

- Claims a guaranteed outcome, certain return, or risk-free view.
- Gives personalized buy/sell/position-sizing instructions.
- Uses current market prices, laws, filings, or news without current sourcing.
- Cites a source that does not support the sentence.
- Mixes fiscal-year, quarterly, and TTM metrics without labeling.
- Raises confidence despite missing key evidence.
- Reuses an old conclusion after the data snapshot changed.
- Resolves a cross-source numeric conflict by silently picking one side or averaging.

## Confidence Calibration Guide

- 80-90: recent multi-source evidence, complete financials, clear logic, low conflict.
- 65-79: enough evidence for a useful view, but one or two important uncertainties remain.
- 45-64: incomplete evidence, stale data, mixed signals, or event-driven uncertainty.
- 0-44: insufficient evidence; output should be framed as a research checklist, not a thesis.

Confidence should usually stay below 80. Never raise confidence to hide missing data.

## Separation Of Judgments

Keep three evaluations strictly separate — never merge them into one score:

1. **Build quality** — was the report constructed correctly (evidence, metrics, trace)?
2. **Contract compliance** — does the artifact pass the machine-checkable schema/citation gate?
3. **Outcome effectiveness** — did the thesis prove useful after the observation window? (Prospective and historical point-in-time samples must never share a cohort; historical evaluation may only use data available at the time.)
