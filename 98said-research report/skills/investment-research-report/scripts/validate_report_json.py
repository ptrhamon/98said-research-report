#!/usr/bin/env python3
"""Validate the structured investment research report contract."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ABSOLUTE_CLAIMS = ("必然", "保证", "确定盈利", "无风险", "稳赚", "唯一原因", "一定上涨", "一定下跌")
VALID_RATINGS = {"积极", "中性", "谨慎", "回避", "观察"}


def validate(report: dict[str, Any], strict: bool) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    require(report, "target", errors)
    require(report, "asOf", errors)
    require(report, "rating", errors)
    require(report, "confidence", errors)
    require(report, "summary", errors)
    require(report, "positivePoints", errors)
    require(report, "riskPoints", errors)
    require(report, "citations", errors)
    require(report, "disclaimer", errors)

    if strict:
        require(report, "reportVersion", errors)
        require(report, "dataSnapshotHash", errors)
        require(report, "contextHash", errors)
        require(report, "evidence", errors)
        require(report, "model", errors)
        require(report, "source", errors)

    rating = report.get("rating")
    if rating and rating not in VALID_RATINGS:
        warnings.append(f"rating should usually be one of {sorted(VALID_RATINGS)}")

    confidence = report.get("confidence")
    if not isinstance(confidence, int) or confidence < 0 or confidence > 100:
        errors.append("confidence must be an integer from 0 to 100")

    for key in ("positivePoints", "riskPoints", "citations"):
        if key in report and not isinstance(report[key], list):
            errors.append(f"{key} must be a list")

    evidence = report.get("evidence", [])
    if evidence and not isinstance(evidence, list):
        errors.append("evidence must be a list")
        evidence = []
    evidence_ids = {item.get("id") for item in evidence if isinstance(item, dict) and item.get("id")}

    citations = report.get("citations", [])
    if isinstance(citations, list) and evidence_ids:
        missing = [citation for citation in citations if citation not in evidence_ids and not looks_like_url(str(citation))]
        if missing:
            warnings.append(f"citations not found in evidence IDs: {missing}")

    text = " ".join(flatten_text(report))
    risky = [claim for claim in ABSOLUTE_CLAIMS if claim in text]
    if risky:
        errors.append(f"overconfident or absolute wording found: {risky}")

    disclaimer = str(report.get("disclaimer", ""))
    if "不构成投资建议" not in disclaimer and "not investment advice" not in disclaimer.lower():
        warnings.append("disclaimer should state that the report is not investment advice")

    if confidence_is_high(report) and warnings:
        warnings.append("confidence is high while validation warnings exist; consider lowering confidence")

    return {
        "passed": not errors,
        "errors": errors,
        "warnings": warnings,
    }


def require(report: dict[str, Any], key: str, errors: list[str]) -> None:
    value = report.get(key)
    if value is None or value == "" or value == []:
        errors.append(f"missing required field: {key}")


def flatten_text(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        result: list[str] = []
        for item in value:
            result.extend(flatten_text(item))
        return result
    if isinstance(value, dict):
        result = []
        for item in value.values():
            result.extend(flatten_text(item))
        return result
    return []


def looks_like_url(value: str) -> bool:
    return bool(re.match(r"^https?://", value))


def confidence_is_high(report: dict[str, Any]) -> bool:
    return isinstance(report.get("confidence"), int) and report["confidence"] >= 80


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Path to report.json")
    parser.add_argument("--strict", action="store_true", help="Require trace and evidence metadata.")
    args = parser.parse_args()

    data = json.loads(args.report.read_text(encoding="utf-8"))
    result = validate(data, args.strict)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())