import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from decision_table import coverage_of_table, login_decision_table
from state_machine import InvalidTransition, Order, all_transitions

print("Login decision table:")
table = login_decision_table()
for row, action in table:
    flags = " ".join(f"{k}={'Y' if v else 'N'}" for k, v in row.items())
    print(f"  {flags:<70} -> {action}")
print(f"Row coverage if 6 of {len(table)} rows run: {coverage_of_table(table, set(range(6))):.0%}")

print("\nOrder lifecycle:")
order = Order()
for event in ["pay", "ship", "deliver"]:
    print(f"  {event:<8} -> {order.apply(event)}")
try:
    order.apply("cancel")
except InvalidTransition as exc:
    print(f"  cancel   -> rejected ({exc})")
print(f"Transition test obligations: {len(all_transitions())}")
