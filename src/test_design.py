"""Black box test design helpers: equivalence partitioning and boundary
value analysis, with a small system under test to practise on."""
from __future__ import annotations


def equivalence_partitions(low: float, high: float) -> dict[str, list[float]]:
    """Representative values for invalid-low, valid, and invalid-high classes."""
    if low > high:
        raise ValueError("low must not exceed high")
    return {
        "invalid_below": [low - 1],
        "valid": [low, (low + high) / 2, high],
        "invalid_above": [high + 1],
    }


def boundary_values(low: float, high: float) -> list[float]:
    """Classic boundary values: min-1, min, min+1, max-1, max, max+1."""
    return sorted({low - 1, low, low + 1, high - 1, high, high + 1})


def grade_for_marks(marks: float) -> str:
    """System under test: convert marks (0-100) to a letter grade."""
    if marks < 0 or marks > 100:
        raise ValueError("marks must be between 0 and 100")
    if marks >= 85:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 55:
        return "C"
    if marks >= 40:
        return "D"
    return "F"


def generate_grade_test_cases() -> list[tuple[float, str]]:
    """Boundary based test cases with expected grades, ready for pytest."""
    expected = {}
    for value in boundary_values(0, 100) + [39, 40, 54, 55, 69, 70, 84, 85]:
        try:
            expected[value] = grade_for_marks(value)
        except ValueError:
            expected[value] = "ValueError"
    return sorted(expected.items())
