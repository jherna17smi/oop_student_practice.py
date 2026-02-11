# OOP Student Practice (Python)
Hello my name is Jose A. Hernandez Soto
This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python by modeling students and their grades. It practices working with **classes, objects, lists, tuples, sets, dictionaries, regular expressions, and error handling** in a single Python script.

---

## 🎯 Project Objectives

- Practice creating and using Python classes
- Apply OOP concepts such as attributes and methods
- Work with Python data structures:
  - Lists
  - Tuples
  - Sets
  - Dictionaries
- Use `try / except` for error handling
- Apply **regular expressions** for email validation
- Build clean, readable, and well-documented Python code

---

## 📁 Project Structure

---

## 🧩 Features Implemented

### Student Class
The `Student` class includes:
- **Attributes**
  - `name` (string)
  - `email` (string)
  - `grades` (list of integers)

- **Methods**
  - `add_grade(grade)` – adds a grade to the list
  - `average_grade()` – returns the average grade
  - `display_info()` – prints student details
  - `grades_tuple()` – returns grades as an immutable tuple

---

### Object Creation & Usage
- Three `Student` objects are created with initial grades
- Two additional grades are added to each student
- Student information and averages are printed

---

### Dictionary Integration
- A dictionary maps **student emails → Student objects**
- `get_student_by_email(email)` retrieves students using `dict.get()`

---

### Set, Tuple, and List Operations
- A **set** collects all unique grades across students
- Tuple immutability is demonstrated using `try / except`
- List operations include:
  - `pop()` to remove the last grade
  - Accessing first and last grades
  - Using `len()` to count grades

---

## ⭐ Bonus Features (Optional)

- **Regex Email Validation**
  - Ensures emails follow the format `name@domain.com`
- **Grade Analysis**
  - Counts how many grades are **above 90 across all students**

---

## ▶️ How to Run the Project (VS Code)

### Prerequisites
- Python **3.8+**
- Visual Studio Code
- Python extension for VS Code (recommended)

---

### Setup Instructions

1. **Clone or Download** the repository
2. Open the folder in **VS Code**
3. Ensure Python is installed:
   ```bash
   python --version



