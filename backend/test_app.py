import unittest

import app


class StudentMarksCalculationTests(unittest.TestCase):
    def test_calculate_student_summary(self):
        item = {
            "english_marks": "82",
            "mathematics_marks": "90",
            "science_marks": "88",
            "social_science_marks": "76",
            "hindi_marks": "85",
        }

        summary = app._calculate_student_summary(item)

        self.assertEqual(summary["total_marks"], "421")
        self.assertEqual(summary["percentage"], "84.2")
        self.assertEqual(summary["grade"], "A")

    def test_calculate_student_summary_with_missing_marks(self):
        item = {"english_marks": "70"}

        summary = app._calculate_student_summary(item)

        self.assertEqual(summary["total_marks"], "70")
        self.assertEqual(summary["percentage"], "70.0")
        self.assertEqual(summary["grade"], "C")


if __name__ == "__main__":
    unittest.main()
