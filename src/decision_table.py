"""Decision table testing: enumerate condition combinations and the
expected action for each, so no rule combination is left untested."""
from __future__ import annotations

import itertools


def all_combinations(conditions: list[str]) -> list[dict[str, bool]]:
    """Every True/False combination of the named conditions (2^n rows)."""
    return [dict(zip(conditions, values))
            for values in itertools.product([False, True], repeat=len(conditions))]


def login_decision_table() -> list[tuple[dict[str, bool], str]]:
    """Worked example: login rules as a decision table.

    Rules: valid credentials + active account -> allow; locked account
    always denies; invalid credentials deny and count toward lockout.
    """
    conditions = ["valid_credentials", "account_active", "account_locked"]
    table = []
    for row in all_combinations(conditions):
        if row["account_locked"]:
            action = "deny: account locked"
        elif row["valid_credentials"] and row["account_active"]:
            action = "allow login"
        elif row["valid_credentials"]:
            action = "deny: account inactive"
        else:
            action = "deny: invalid credentials"
        table.append((row, action))
    return table


def coverage_of_table(table: list, executed_rows: set[int]) -> float:
    """Fraction of decision table rows exercised by a test run."""
    if not table:
        return 1.0
    return len(executed_rows & set(range(len(table)))) / len(table)
