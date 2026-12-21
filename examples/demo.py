import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from test_design import boundary_values, equivalence_partitions, generate_grade_test_cases
from defect_triage import priority_label, triage_score

print("Equivalence partitions for marks 0-100:", equivalence_partitions(0, 100))
print("Boundary values:", boundary_values(0, 100))
print("Generated grade test cases:")
for marks, expected in generate_grade_test_cases():
    print(f"  marks={marks:>5} -> {expected}")
score = triage_score("critical", "always", user_facing=True, workaround=False)
print(f"\nLogin crash triage score: {score} ({priority_label(score)})")
