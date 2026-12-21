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
