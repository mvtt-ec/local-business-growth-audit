"""Deterministic scoring utilities."""

from __future__ import annotations

from typing import Iterable, Mapping, Any


def normalized_score(checks: Iterable[Mapping[str, Any]]) -> float | None:
    """Return a 0-100 normalized score across checks with scores 0, 1, or 2.

    Checks whose score is None are excluded from the denominator.
    Raises ValueError for any other score value.
    """
    scored: list[int] = []
    for check in checks:
        score = check.get("score")
        if score is None:
            continue
        if score not in (0, 1, 2):
            raise ValueError(f"Invalid check score: {score!r}")
        scored.append(score)

    if not scored:
        return None

    return round(sum(scored) / (2 * len(scored)) * 100, 2)


def summarize(audit: Mapping[str, Any]) -> dict[str, Any]:
    """Summarize a parsed audit record."""
    checks = list(audit.get("checks", []))
    scored_checks = [c for c in checks if c.get("score") is not None]
    return {
        "business": audit.get("business", {}).get("name", "Unknown business"),
        "score": normalized_score(checks),
        "checks_scored": len(scored_checks),
        "critical_findings": sum(1 for c in checks if c.get("priority") == "critical"),
        "high_priority_findings": sum(1 for c in checks if c.get("priority") == "high"),
    }
