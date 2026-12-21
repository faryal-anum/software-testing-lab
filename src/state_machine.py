"""State transition testing with a small order lifecycle model.

Students can generate valid transition tours and check that invalid
transitions (for example shipping a cancelled order) are rejected.
"""
from __future__ import annotations

TRANSITIONS: dict[str, dict[str, str]] = {
    "placed": {"pay": "paid", "cancel": "cancelled"},
    "paid": {"ship": "shipped", "refund": "refunded"},
    "shipped": {"deliver": "delivered", "return": "returned"},
    "delivered": {"return": "returned"},
    "cancelled": {},
    "refunded": {},
    "returned": {},
}


class InvalidTransition(Exception):
    pass


class Order:
    def __init__(self) -> None:
        self.state = "placed"
        self.history = ["placed"]

    def apply(self, event: str) -> str:
        allowed = TRANSITIONS[self.state]
        if event not in allowed:
            raise InvalidTransition(f"cannot {event} an order in state {self.state}")
        self.state = allowed[event]
        self.history.append(self.state)
        return self.state


def all_transitions() -> list[tuple[str, str, str]]:
    """Every (from_state, event, to_state) triple: the test obligations
    for full transition coverage."""
    return [(state, event, nxt)
            for state, events in TRANSITIONS.items()
            for event, nxt in events.items()]


def transition_coverage(exercised: set[tuple[str, str, str]]) -> float:
    total = set(all_transitions())
    return len(exercised & total) / len(total) if total else 1.0
