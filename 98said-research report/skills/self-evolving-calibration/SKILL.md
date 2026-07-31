---
name: self-evolving-calibration
description: Safely self-improve an AI research/analysis system through offline, evidence-bound runtime calibration — cohorts, chronological train/holdout splits, allowlisted settings, promotion gates, monitoring and rollback. Use when the user asks to 让系统自我进化/自我校准, calibrate model confidence from historical runs, build an evolve/promotion loop, or prevent an agent from gaming its own quality gates.
---

# Safe Self-Evolving Calibration

## Core Stance

Self-evolution here means **offline, evidence-bound runtime calibration** — NOT autonomous code deployment. The loop may tune a small allowlist of runtime settings (e.g. confidence offsets); it can never lower research, compliance, release, or human-signoff gates.

## The Loop (10 Steps)

1. **Audit (read-only)**: scan completed runs without writing any state. Report eligible samples, cohort distribution, rejection reasons, readiness. Never use the promotion command just to inspect readiness.
2. **Cohort grouping**: group eligible runs by task kind, asset class, and horizon. Never mix cohorts — in particular, **prospective and historical point-in-time samples are always isolated**.
3. **Select one cohort**: only the largest coherent cohort feeds one experiment.
4. **Chronological split**: earliest 70% -> train, latest 30% -> holdout. Never shuffle — random splits leak the future into training.
5. **Weighted evidence**: prediction hit rate is weighted by the real number of reviewed predictions, so one small run cannot outweigh a large review set.
6. **Candidate generation**: learn ONLY from train; the candidate may change only allowlisted settings.
7. **Promotion gate**: requires score gain above threshold (e.g. >= 0.02), no protected-dimension regression, no blocker increase, no policy violation. A secondary "learned prediction" path may allow promotion when the candidate has strictly more reviewed prediction samples than the active profile.
8. **Immutable profiles**: each promoted profile is hash-checked and immutable; state lives in a dedicated evolution directory (active profile + experiments + metrics).
9. **Monitoring**: wait for N new same-cohort runs, apply noise tolerances (score/dimension/blocker), then complete or automatically roll back to the prior profile.
10. **Code proposals**: any code-level change is a proposal only — diff-checked against forbidden paths and always requiring human approval. Never auto-applied.

## Allowlist / Forbidden Boundary

Allowlisted (auto-promotable) — keep this list tiny:

- confidence calibration cap when data gaps exist (`maxConfidenceWithGaps`)
- confidence offset
- prediction policy learned from reviewed outcomes

Forbidden (can never be auto-changed):

- evaluation weights and quality thresholds
- compliance thresholds and release requirements
- human sign-off requirements
- the evolution policy itself
- environment secrets and formal research-run archives

Unknown settings default to **not** auto-promotable.

## Sample Eligibility

A run is eligible only when its outcome artifacts are complete and consistent: a frozen prediction contract, outcome observations, an outcome review, and a decision-value evaluation — all passing hash, source-license, horizon, and cohort checks. Pending or unreviewed prediction rows are excluded.

## Anti-Gaming Discipline (Hard-Won Lessons)

- **The score is computed from recorded dimension values** of each sample. Hardcoding identical dimension scores across samples produces zero gain and zero learning — dimension values must honestly reflect real data completeness and reasoning quality.
- **Duplicate corpus detection**: the experiment ID is derived from the corpus hash. Re-running on the same corpus is a duplicate and never promotes; to promote again you must add genuinely new samples.
- **One activation per run**: each evolution cycle can promote at most one profile version.
- **Diminishing returns are a stop signal**: when honest dimension values approach their real ceiling and holdout replay plateaus, further cycles only bump version numbers. Stop instead of inflating inputs.
- **Chronological split implications**: old samples land in train, new samples in holdout. To grow the train set past the active profile's sample count, add enough new samples overall (not just relabel old ones).
- The framework must be designed so that **faking gains is harder than earning them**: gains below threshold never promote, and dimension scores cannot be trusted unless they trace back to real run artifacts.

## Minimal Reference Layout

```text
evolution/
  active.json          # pointer to active profile
  STATE.json           # loop state
  profiles/            # immutable, hash-checked profiles
  experiments/         # one experiment per corpus hash
  metrics/             # replay/monitoring metrics
  code-proposals/      # human-approval-only diffs
```

## Example Score Formula (Adapt Weights To Your Domain)

```
score = 0.25*evidenceCoverage + 0.20*answerCoverage + 0.15*domainReasoning
      + 0.15*(1 - hallucinationRisk) + 0.10*conclusionConsistency
      + 0.10*confidenceCalibration + 0.05*traceCompleteness
```

The exact weights matter less than the invariants: honest inputs, chronological splits, tiny allowlist, hard promotion gates, monitored rollback, human-owned code changes.
