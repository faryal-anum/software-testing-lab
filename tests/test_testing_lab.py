import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from test_design import boundary_values, equivalence_partitions, grade_for_marks
from defect_triage import priority_label, triage_score

class TestDesign(unittest.TestCase):
    def test_boundary_values(self):
        self.assertEqual(boundary_values(0, 100), [-1, 0, 1, 99, 100, 101])

    def test_partitions_cover_classes(self):
        parts = equivalence_partitions(0, 100)
        self.assertEqual(parts["invalid_below"], [-1])
        self.assertIn(50, parts["valid"])

    def test_grade_boundaries(self):
        self.assertEqual(grade_for_marks(85), "A")
        self.assertEqual(grade_for_marks(84), "B")
        self.assertEqual(grade_for_marks(40), "D")
        with self.assertRaises(ValueError):
            grade_for_marks(101)

    def test_triage_orders_by_urgency(self):
        urgent = triage_score("critical", "always", True, False)
        minor = triage_score("cosmetic", "rare", False, True)
        self.assertGreater(urgent, minor)
        self.assertTrue(priority_label(urgent).startswith("P1"))

if __name__ == "__main__":
    unittest.main()

from decision_table import all_combinations, coverage_of_table, login_decision_table
from state_machine import InvalidTransition, Order, all_transitions, transition_coverage

class TestDecisionTable(unittest.TestCase):
    def test_combination_count(self):
        self.assertEqual(len(all_combinations(["a", "b", "c"])), 8)

    def test_locked_account_always_denied(self):
        for row, action in login_decision_table():
            if row["account_locked"]:
                self.assertIn("locked", action)

    def test_only_one_allow_row(self):
        allows = [a for _, a in login_decision_table() if a == "allow login"]
        self.assertEqual(len(allows), 1)

    def test_table_coverage(self):
        table = login_decision_table()
        self.assertEqual(coverage_of_table(table, set(range(len(table)))), 1.0)

class TestStateMachine(unittest.TestCase):
    def test_happy_path(self):
        order = Order()
        for event in ["pay", "ship", "deliver"]:
            order.apply(event)
        self.assertEqual(order.state, "delivered")
        self.assertEqual(order.history, ["placed", "paid", "shipped", "delivered"])

    def test_invalid_transition_rejected(self):
        order = Order()
        order.apply("cancel")
        with self.assertRaises(InvalidTransition):
            order.apply("pay")

    def test_transition_coverage(self):
        exercised = {("placed", "pay", "paid"), ("paid", "ship", "shipped")}
        self.assertAlmostEqual(transition_coverage(exercised), 2 / len(all_transitions()))
