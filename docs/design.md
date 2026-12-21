# Teaching notes

## Why these examples

Students often learn test design techniques as definitions and then cannot apply them. Each module here pairs one technique with a concrete system under test and generates the test obligations automatically, so the step from theory to test cases is visible.

## How to use in class

1. **Equivalence partitioning and boundary value analysis** with the grade calculator. Ask students to predict the expected grade at 84 and 85 before running the demo.
2. **Decision tables** with login rules. The table has exactly one "allow login" row out of eight; ask why, and which rows a lazy test suite would miss.
3. **State transitions** with the order lifecycle. Students list invalid transitions first, then check against the model. Transition coverage turns "test more" into a countable obligation.
4. **Defect triage** as a discussion exercise: two teams score the same defect and defend their priority.

## Design choices

- Pure functions and small classes, so every line can be explained on a whiteboard.
- Coverage helpers return fractions, connecting technique to measurement.
- No frameworks: students run everything with the standard library alone.
