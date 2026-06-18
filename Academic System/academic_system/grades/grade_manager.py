"""Grade management: record grades and compute GPA."""

import os

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'grades.txt')

GRADE_POINTS = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'E': 0.0}


def _load_grades() -> list:
    grades = []
    if not os.path.exists(DATA_FILE):
        return grades
    with open(DATA_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                parts = line.split('|')
                if len(parts) == 3:
                    sid, cid, grade = parts
                    grades.append({'student_id': sid, 'course_id': cid, 'grade': grade})
    return grades


def _save_grades(grades: list):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        for g in grades:
            f.write(f"{g['student_id']}|{g['course_id']}|{g['grade']}\n")


def add_grade(student_id: str, course_id: str, grade: str) -> tuple[bool, str]:
    grade = grade.upper()
    if grade not in GRADE_POINTS:
        return False, f"Invalid grade '{grade}'. Use A, B, C, D, or E."
    grades = _load_grades()
    # Update if already exists
    for g in grades:
        if g['student_id'] == student_id and g['course_id'] == course_id:
            g['grade'] = grade
            _save_grades(grades)
            return True, f"Grade updated to {grade} for {student_id} in {course_id}."
    grades.append({'student_id': student_id, 'course_id': course_id, 'grade': grade})
    _save_grades(grades)
    return True, f"Grade {grade} recorded for {student_id} in {course_id}."


def get_grades_by_student(student_id: str) -> list:
    return [g for g in _load_grades() if g['student_id'] == student_id]


def get_grades_by_course(course_id: str) -> list:
    return [g for g in _load_grades() if g['course_id'] == course_id]


def calculate_gpa(student_id: str, courses: dict) -> float | None:
    """Calculate GPA weighted by course credits."""
    grades = get_grades_by_student(student_id)
    if not grades:
        return None
    total_points = 0.0
    total_credits = 0
    for g in grades:
        course = courses.get(g['course_id'])
        if course:
            credits = course['credits']
            total_points += GRADE_POINTS[g['grade']] * credits
            total_credits += credits
    if total_credits == 0:
        return None
    return round(total_points / total_credits, 2)
