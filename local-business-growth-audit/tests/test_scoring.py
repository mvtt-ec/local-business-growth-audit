import pytest

from local_business_growth_audit.scoring import normalized_score, summarize


def test_normalized_score():
    checks = [{"score": 0}, {"score": 1}, {"score": 2}, {"score": 2}]
    assert normalized_score(checks) == 62.5


def test_unscored_checks_are_excluded():
    checks = [{"score": 2}, {"score": None}]
    assert normalized_score(checks) == 100.0


def test_no_scored_checks_returns_none():
    assert normalized_score([{"score": None}]) is None


def test_invalid_score_raises():
    with pytest.raises(ValueError):
        normalized_score([{"score": 3}])


def test_summary_counts_priorities():
    audit = {
        "business": {"name": "Example"},
        "checks": [
            {"score": 0, "priority": "critical"},
            {"score": 1, "priority": "high"},
            {"score": 2, "priority": "low"},
        ],
    }
    result = summarize(audit)
    assert result["business"] == "Example"
    assert result["score"] == 50.0
    assert result["critical_findings"] == 1
    assert result["high_priority_findings"] == 1
