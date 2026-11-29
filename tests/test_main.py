import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from main import (add_student, find_student, update_student, delete_student,
                  calculate_average, calculate_grade, generate_report, save_data, load_data)

class StudentSystemTests(unittest.TestCase):
    def setUp(self):
        self.students = []

    def test_add_and_search(self):
        add_student(self.students, "R01", "Asha", 19, [80, 90], 95)
        self.assertEqual(find_student(self.students, "r01")["name"], "Asha")

    def test_duplicate_roll_rejected(self):
        add_student(self.students, "R01", "Asha", 19, [80], 90)
        with self.assertRaises(ValueError):
            add_student(self.students, "R01", "Ravi", 20, [70], 80)

    def test_invalid_marks_rejected(self):
        with self.assertRaises(ValueError):
            add_student(self.students, "R01", "Asha", 19, [101], 90)

    def test_update(self):
        add_student(self.students, "R01", "Asha", 19, [80], 90)
        update_student(self.students, "R01", name="Asha Patil", attendance=88)
        self.assertEqual(find_student(self.students, "R01")["name"], "Asha Patil")
        self.assertEqual(find_student(self.students, "R01")["attendance"], 88)

    def test_delete(self):
        add_student(self.students, "R01", "Asha", 19, [80], 90)
        delete_student(self.students, "R01")
        self.assertIsNone(find_student(self.students, "R01"))

    def test_average_and_grade_boundaries(self):
        self.assertEqual(calculate_average([50, 70]), 60)
        self.assertEqual(calculate_grade(90), "A+")
        self.assertEqual(calculate_grade(49.99), "F")

    def test_report(self):
        student = add_student(self.students, "R01", "Asha", 19, [80, 100], 92)
        report = generate_report(student)
        self.assertEqual(report["average"], 90)
        self.assertEqual(report["grade"], "A+")

    def test_file_save_load(self):
        add_student(self.students, "R01", "Asha", 19, [80], 90)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "records.json"
            save_data(self.students, path)
            self.assertEqual(load_data(path)[0]["roll_no"], "R01")

    def test_missing_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(load_data(Path(folder) / "missing.json"), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
