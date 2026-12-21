# Software Testing Lab

Hands on Python examples for core black box testing techniques, written for my software quality engineering students and anyone learning systematic test design.

## What is inside

- `src/test_design.py` — equivalence partitioning and boundary value analysis helpers, plus a grade calculator as the system under test and automatic boundary test case generation.
- `src/defect_triage.py` — an explainable defect triage score based on severity, frequency, user impact, and workaround availability, mapped to priority labels.
- `examples/demo.py` — prints partitions, boundary values, generated test cases, and a triage example.
- `tests/` — unit tests for every helper.

## Quick start

```bash
python examples/demo.py
python -m unittest discover tests
```

No external dependencies; Python 3.10 or newer.

## Author

Faryal Anum, Lecturer in Software Engineering, NASTP Institute of Information Technology (NIIT), Lahore.
