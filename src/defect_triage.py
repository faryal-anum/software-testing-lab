"""Simple, explainable defect triage scoring for student QA teams."""
from __future__ import annotations

SEVERITY_WEIGHTS = {"critical": 40, "major": 25, "minor": 10, "cosmetic": 3}
FREQUENCY_WEIGHTS = {"always": 30, "often": 20, "sometimes": 10, "rare": 3}


def triage_score(severity: str, frequency: str, user_facing: bool, workaround: bool) -> int:
    """Score 0-100. Higher means fix sooner."""
    if severity not in SEVERITY_WEIGHTS:
        raise ValueError(f"unknown severity: {severity}")
    if frequency not in FREQUENCY_WEIGHTS:
        raise ValueError(f"unknown frequency: {frequency}")
    score = SEVERITY_WEIGHTS[severity] + FREQUENCY_WEIGHTS[frequency]
    score += 20 if user_facing else 0
    score -= 10 if workaround else 0
    return max(0, min(100, score))


def priority_label(score: int) -> str:
    if score >= 70:
        return "P1: fix immediately"
    if score >= 45:
        return "P2: fix this sprint"
    if score >= 25:
        return "P3: schedule"
    return "P4: backlog"
