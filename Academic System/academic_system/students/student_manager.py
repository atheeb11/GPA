"""Student management: add, retrieve, list, and delete student records."""

import os
from .validation import validate_student_id, validate_name

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'students.txt')


def _load_students() -> dict:
    """Load all students from the data file into a dict keyed by student_id."""
    students = {}
    if not os.path.exists(DATA_FILE):
        return students
    with open(DATA_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                parts = line.split('|')
                if len(parts) == 3:
                    sid, name, email = parts
                    students[sid] = {'id': sid, 'name': name, 'email': email}
    return students


def _save_students(students: dict):
    """Persist all students to the data file."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        for s in students.values():
            f.write(f"{s['id']}|{s['name']}|{s['email']}\n")


def add_student(student_id: str, name: str, email: str) -> tuple[bool, str]:
    """Add a new student. Returns (success, message)."""
    if not validate_student_id(student_id):
        return False, "Invalid student ID format. Use format STU001."
    if not validate_name(name):
        return False, "Invalid name. Use letters and spaces only."
    if not email or '@' not in email:
        return False, "Invalid email address."

    students = _load_students()
    if student_id in students:
        return False, f"Student ID {student_id} already exists."

    students[student_id] = {'id': student_id, 'name': name, 'email': email}
    _save_students(students)
    return True, f"Student '{name}' added successfully."


def get_student(student_id: str) -> dict | None:
    """Return a student dict or None if not found."""
    return _load_students().get(student_id)


def list_students() -> list:
    """Return a list of all student dicts."""
    return list(_load_students().values())


def delete_student(student_id: str) -> tuple[bool, str]:
    """Remove a student by ID. Returns (success, message)."""
    students = _load_students()
    if student_id not in students:
        return False, f"Student ID {student_id} not found."
    name = students[student_id]['name']
    del students[student_id]
    _save_students(students)
    return True, f"Student '{name}' deleted successfully."
