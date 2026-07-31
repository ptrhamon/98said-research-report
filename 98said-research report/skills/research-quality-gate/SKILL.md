---
name: research-quality-gate
description: Enforce a hard "95+ institutional quality" gate on investment research reports — evidence coverage, multi-source cross-checks, financial metric packs, valuation frameworks, and blockers. Use when the user asks to 审核研报质量, review/grade a research report, build a quality gate, decide whether a report is publishable, or distinguish a formal report from a draft/checklist.
---

# Research Quality Gate (95+ Standard)

## Non-Negotiable Definition

A 95+ report is not a prettier Markdown file. It is a **reproducible research package** with complete data, multi-source evidence, explainable metrics, balanced scenarios, trace metadata, and a hard quality gate. A report can be useful below 95, but it must be labeled as a **draft, observation note, or research checklist** — never silently presented as formal research.

To pass 95+, ALL of these must be true:

- Quality score >= 95.
- Zero blockers.
- Every material claim has an evidence ID.
- Fresh market data is within the SLA for the report horizon.
- Official or licensed evidence is present and cross-checked.
- The report avoids personalized investment advice.

## Gate Layers

Quality is layered — passing a lower gate never implies a higher one:

1. `draft` — structurally complete, may have gaps.
2. `contract` — schema/citation/traceability contract passes (machine-checkable).
3. `member` — editorially signed for a member audience.
4. `formal95` — passes the 95+ standard, human sign-off required.
5. `outcomeEffectiveness` — evaluated after the fact against real outcomes (separate from build quality; never merged into one score).

Key invariant: **the agent can draft, but the gate decides readiness.** No agent may bypass, weaken, or self-certify a gate.

## Hard Gates By Category

### 1. Data Source Coverage
- At least **3 independent source families** for market/theme reports.
- At least **3-5 official/licensed evidence records** for company reports.
- **No single-source report can pass 95.**

### 2. Evidence & Citations
- Every material claim must cite a valid evidence ID that exists in the evidence/citations list.
- Evidence snippets must be inspectable and point back to raw files or URLs.
- Claim-to-evidence coverage below 95% blocks. Citation coverage below 90% blocks.
- Store raw source payloads (PDF/HTML/JSON) under run inputs; assign stable evidence IDs before generation.

### 3. Financial Metric Pack
Company reports require: revenue & growth, net profit & growth, gross/net margin, ROE, operating cash flow / net profit, debt ratio, receivables/revenue; capex/R&D, dividends, FCF, and peer PE/PB/PS/EV where relevant.

Theme/sector reports require: universe count, advance/decline breadth, turnover & change, main inflow/outflow, top/bottom constituents, index comparison, cross-source board classification.

- Missing core metrics block. **Mixed period labels (FY vs Q vs TTM without labels) block.**
- Derived metrics must include source evidence IDs.

### 4. Valuation & Peers
- Company report without valuation cannot pass 95.
- Sector/theme report without peer or basket comparison cannot pass 95.
- Require: peer set with rationale, current valuation + historical percentile, scenario valuation (not just current PE), and a clear line between observed valuation and model inference.

### 5. Industry / Event / Catalyst Context
- No industry/event context means no 95+.
- Must state: demand indicators, pricing signals, policy signals, competitive signals, event calendar, and **what would change the thesis**.
- Short-horizon forecasts must include invalidation triggers.

### 6. Cross-Validation
- Cross-check important numeric fields across at least two sources when available.
- Unresolved cross-source conflicts on material numbers block the gate (do not average them away silently).

## Scoring Rubric

Score each dimension 0-1, weighted:

| Dimension | Weight | Pass |
| --- | ---: | ---: |
| Evidence coverage | 0.25 | >= 0.60 |
| Answer/report coverage | 0.20 | >= 0.70 |
| Financial reasoning | 0.15 | >= 0.60 |
| Hallucination risk (inverted) | 0.15 | <= 0.35 risk |
| Conclusion consistency | 0.10 | >= 0.60 |
| Confidence calibration | 0.10 | >= 0.60 |
| Trace completeness | 0.05 | >= 0.80 |

See `references/quality-checklist.md` for the full review checklist and red flags.

## Output Of A Gate Review

When asked to review a report, output:

```json
{
  "score": 0,
  "gateLevel": "draft|contract|member|formal95",
  "publishable": false,
  "blockers": ["..."],
  "warnings": ["..."],
  "dimensionScores": {},
  "requiredFixes": ["ordered, concrete, smallest-change-first"]
}
```

Never inflate the score to be polite. A blocked report with a clear fix list is more valuable than a falsely passed one.
