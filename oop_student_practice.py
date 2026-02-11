"""
oop_student_practice.py

Student Grades OOP Practice
- Student class with: name, email, grades (list of ints)
- Methods: add_grade, average_grade, display_info, grades_tuple
- Create 3 students, add 2 grades each, display info + averages
- Dictionary mapping email -> Student, lookup via dict.get()
- Set of unique grades
- Tuple immutability demo (try/except)
- List operations: pop last grade, print first/last, len()
BONUS (Optional):
- Regex email validation: name@domain.com
- Count total grades > 90 across all students
"""

from __future__ import annotations
import re
from typing import List, Optional


# BONUS: Regex email validation (simple "name@domain.com" style)
# Accepts letters/numbers and . _ % + - before @, then domain + dot + TLD
EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


class Student:
    def __init__(self, name: str, email: str, grades: Optional[List[int]] = None) -> None:
        self.name = name.strip()
        self.email = email.strip()
        self.grades = grades if grades is not None else []

        # BONUS: validate email format using regex
        if not self.is_valid_email(self.email):
            raise ValueError(f"Invalid email format (expected name@domain.com): {self.email}")

        # Validate initial grades if provided
        for g in self.grades:
            self._validate_grade(g)

    @staticmethod
    def is_valid_email(email: str) -> bool:
        return bool(EMAIL_PATTERN.match(email))

    @staticmethod
    def _validate_grade(grade: int) -> None:
        if not isinstance(grade, int):
            raise TypeError("Grade must be an integer.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")

    def add_grade(self, grade: int) -> None:
        """Adds a grade to the grades list."""
        self._validate_grade(grade)
        self.grades.append(grade)

    def average_grade(self) -> float:
        """Returns the average of all grades (0.0 if none)."""
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

    def display_info(self) -> None:
        """Prints the student's name, email, and grades."""
        print(f"Name:  {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    def grades_tuple(self) -> tuple:
        """Returns the grades as an immutable tuple."""
        return tuple(self.grades)


def get_student_by_email(student_dict: dict, email: str) -> Optional[Student]:
    """Return a Student by email using dict.get()."""
    return student_dict.get(email)


def main() -> None:
    # --- Create 3 students with initial grades ---
    student1 = Student("Alice Hernandez", "alice.hernandez@example.com", [88, 92, 79])
    student2 = Student("Brian Smith", "brian.smith@example.com", [95, 87, 90])
    student3 = Student("Carla Gomez", "carla.gomez@example.com", [100, 85, 91])

    students = [student1, student2, student3]

    # Add 2 new grades to each student
    student1.add_grade(84)
    student1.add_grade(97)

    student2.add_grade(76)
    student2.add_grade(93)

    student3.add_grade(89)
    student3.add_grade(94)

    # Print info and averages
    print("\n=== STUDENT INFO + AVERAGES ===")
    for s in students:
        s.display_info()
        print(f"Average: {s.average_grade():.2f}")
        print("-" * 30)

    # --- Dictionary mapping emails to Student objects ---
    student_dict = {s.email: s for s in students}

    print("\n=== LOOKUP BY EMAIL (dict.get) ===")
    lookup_email = "brian.smith@example.com"
    found = get_student_by_email(student_dict, lookup_email)
    if found:
        print(f"Found student for {lookup_email}: {found.name}")
    else:
        print(f"No student found for {lookup_email}")

    # --- Unique grades in a set ---
    unique_grades = set()
    for s in students:
        unique_grades.update(s.grades)

    print("\n=== UNIQUE GRADES (SET) ===")
    print(unique_grades)

    # --- Demonstrate tuple immutability ---
    print("\n=== TUPLE IMMUTABILITY DEMO ===")
    t = student1.grades_tuple()
    print("grades_tuple:", t)
    try:
        t[0] = 999  # type: ignore
    except TypeError as e:
        print("Caught TypeError (tuples are immutable):", e)

    # --- List operations: pop last grade, first/last, len() ---
    print("\n=== LIST OPERATIONS ===")
    print("Before pop (student2):", student2.grades)
    if student2.grades:
        popped = student2.grades.pop()
        print("Popped last grade:", popped)
    print("After pop (student2):", student2.grades)

    if student2.grades:
        print("First grade:", student2.grades[0])
        print("Last grade:", student2.grades[-1])
        print("Number of grades (len):", len(student2.grades))
    else:
        print("No grades left after pop() to show first/last/len.")

    # BONUS: Count total grades > 90 across ALL students
    total_above_90 = sum(1 for s in students for g in s.grades if g > 90)
    print("\n=== BONUS: TOTAL GRADES ABOVE 90 (ALL STUDENTS) ===")
    print("Total grades > 90 across all students:", total_above_90)

    print("\nDone.")


if __name__ == "__main__":
    main()

