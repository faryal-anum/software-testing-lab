# Software Testing Lab

Hands on Python examples for core black box testing techniques, written for my software quality engineering students and anyone learning systematic test design. Every technique comes with a small system under test, generated test cases, and unit tests.

## Techniques covered

```mermaid
flowchart TD
    T[Black box test design] --> EP[Equivalence partitioning]
    T --> BVA[Boundary value analysis]
    T --> DT[Decision table testing]
    T --> ST[State transition testing]
    T --> TRI[Defect triage]
    EP --> G[Grade calculator SUT]
    BVA --> G
    DT --> L[Login rules table]
    ST --> O[Order lifecycle model]
    TRI --> P[Priority labels P1 to P4]
```

## Features

- Equivalence partitions and boundary values for numeric ranges, with automatic boundary test case generation for a grade calculator
- Decision table generation: all condition combinations, expected actions, and row coverage
- State transition model of an order lifecycle, invalid transition rejection, and transition coverage obligations
- Explainable defect triage scoring from severity, frequency, user impact, and workaround availability
- Zero external dependencies, Python 3.10 or newer

## Quick start

```bash
python examples/demo.py
python examples/advanced_demo.py
python -m unittest discover tests
```

## Project structure

```
src/test_design.py       partitions, boundary values, grade calculator
src/decision_table.py    decision tables and row coverage
src/state_machine.py     order lifecycle and transition coverage
src/defect_triage.py     triage scoring and priority labels
examples/demo.py         partitions, boundaries, triage demo
examples/advanced_demo.py decision table and state machine demo
tests/test_testing_lab.py unit tests
docs/design.md           teaching notes
```

## Author

Faryal Anum, Software Engineer.

## License

MIT, see [LICENSE](LICENSE).
