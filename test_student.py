import os
import unittest

from student import (
    Student,
    UndergraduateStudent,
    GraduateStudent,
    grades_sort,
    save_students,
    read_students,
)


class StudentTest(unittest.TestCase):
    def test_calculate_average(self):
        student = Student("Ali", 23)
        student.add_grades(80)
        student.add_grades(90)
        student.add_grades(100)
        self.assertEqual(student.calculate_average(), 90)

    def test_invalid_grades(self):
        student = Student("Ali", 23)
        student.add_grades(-1)
        student.add_grades(101)
        self.assertEqual(student.get_grades(), [])

        student.add_grades(0)
        student.add_grades(100)
        self.assertEqual(student.get_grades(), [0, 100])

    def test_no_grades(self):
        student = Student("Ali", 23)
        self.assertEqual(student.get_grades(), [])
        self.assertEqual(student.calculate_average(), 0)
        self.assertEqual(student.calculate_grade(), "N/A")

    def test_save_and_read_file(self):
        filename = "test_students.txt"
        self.addCleanup(lambda: os.path.exists(filename) and os.remove(filename))

        student1 = UndergraduateStudent("Ali", 23, "Engineering")
        student2 = GraduateStudent("Ahmed", 24, "Masters Degree")
        student1.add_grades(80)
        student1.add_grades(90)
        student2.add_grades(70)
        student2.add_grades(100)

        save_students([student1, student2], filename)
        saved_students = read_students(filename)

        self.assertEqual(len(saved_students), 2)

        self.assertIsInstance(saved_students[0], UndergraduateStudent)
        self.assertEqual(saved_students[0].name, "Ali")
        self.assertEqual(saved_students[0].student_id, "23")
        self.assertEqual(saved_students[0].major, "Engineering")
        self.assertEqual(saved_students[0].get_grades(), [80.0, 90.0])

        self.assertIsInstance(saved_students[1], GraduateStudent)
        self.assertEqual(saved_students[1].name, "Ahmed")
        self.assertEqual(saved_students[1].student_id, "24")
        self.assertEqual(saved_students[1].program_title, "Masters Degree")
        self.assertEqual(saved_students[1].get_grades(), [70.0, 100.0])

    def test_missing_file(self):
        filename = "missing_student.txt"
        if os.path.exists(filename):
            os.remove(filename)
        students = read_students(filename)
        self.assertEqual(students, [])

    def test_grades_sort(self):
        low = Student("Low", 1)
        low.add_grades(50)
        high = Student("High", 2)
        high.add_grades(90)
        same = Student("Same", 3)
        same.add_grades(50)

        self.assertEqual(grades_sort([]), [])
        self.assertEqual(grades_sort([low]), [low])
        result = grades_sort([high, low, same])
        self.assertEqual([s.name for s in result], ["Low", "Same", "High"])


if __name__ == "__main__":
    unittest.main()
