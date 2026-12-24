"""Deterministic pre-production checks for NICEPOST WORLD Shorts scripts.

This module does not verify factual accuracy. A human/editorial research step
must confirm every factual claim and source before a script is marked publishable.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class CheckResult:
    passed: bool
    errors: list[str]
    warnings: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def validate_script(script: dict[str, Any]) -> CheckResult:
    errors: list[str] = []
    warnings: list[str] = []

    title = str(script.get("title", "")).strip()
    narration = str(script.get("narration", "")).strip()
    sources = script.get("sources", [])
    claims = script.get("claims", [])
    target_seconds = script.get("target_seconds", 30)

    if not title:
        errors.append("Missing title.")
    if not narration:
        errors.append("Missing narration.")
    if not isinstance(target_seconds, int) or not 15 <= target_seconds <= 60:
        errors.append("target_seconds must be an integer from 15 to 60.")

    words = re.findall(r"\\b[\\w’'-]+\\b", narration)
    if len(words) < 25:
        warnings.append("Narration is very short; check whether it delivers enough value.")
    if len(words) > 170:
        warnings.append("Narration may be too long for a concise Short; check pacing.")

    if not isinstance(claims, list) or not claims:
        errors.append("Add at least one explicit factual claim for editorial review.")
    else:
        for index, claim in enumerate(claims, start=1):
            if not isinstance(claim, dict) or not str(claim.get("text", "")).strip():
                errors.append(f"Claim {index} must contain non-empty text.")
            elif not claim.get("verified", False):
                errors.append(f"Claim {index} is not marked verified.")

    if not isinstance(sources, list) or not sources:
        errors.append("Add at least one source URL for editorial review.")
    else:
        for index, source in enumerate(sources, start=1):
            if not isinstance(source, dict) or not str(source.get("url", "")).startswith(("https://", "http://")):
                errors.append(f"Source {index} must include an http(s) URL.")

    if script.get("language", "English") != "English":
        errors.append("Published narration must be in English.")

    if script.get("approved_for_production", False) is not True:
        errors.append("Script is not approved for production.")

    return CheckResult(passed=not errors, errors=errors, warnings=warnings)
