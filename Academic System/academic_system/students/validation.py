"""Validation utilities for student data."""


def validate_student_id(student_id: str) -> bool:
    if not student_id:
        return False
    return student_id.startswith("STU") and student_id[3:].isdigit() and len(student_id) == 6


def validate_name(name: str) -> bool:
    if not name or not name.strip():
        return False
    return all(c.isalpha() or c.isspace() for c in name)
