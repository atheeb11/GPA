"""Course management: add, retrieve, list, and delete courses."""

import os

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'courses.txt')


def _load_courses() -> dict:
    courses = {}
    if not os.path.exists(DATA_FILE):
        return courses
    with open(DATA_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                parts = line.split('|')
                if len(parts) == 3:
                    cid, name, credits = parts
                    courses[cid] = {'id': cid, 'name': name, 'credits': int(credits)}
    return courses


def _save_courses(courses: dict):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        for c in courses.values():
            f.write(f"{c['id']}|{c['name']}|{c['credits']}\n")


def add_course(course_id: str, name: str, credits: int) -> tuple[bool, str]:
    if not course_id or not name:
        return False, "Course ID and name are required."
    if not isinstance(credits, int) or credits <= 0:
        return False, "Credits must be a positive integer."
    courses = _load_courses()
    if course_id in courses:
        return False, f"Course ID {course_id} already exists."
    courses[course_id] = {'id': course_id, 'name': name, 'credits': credits}
    _save_courses(courses)
    return True, f"Course '{name}' added successfully."


def get_course(course_id: str) -> dict | None:
    return _load_courses().get(course_id)


def list_courses() -> list:
    return list(_load_courses().values())


def delete_course(course_id: str) -> tuple[bool, str]:
    courses = _load_courses()
    if course_id not in courses:
        return False, f"Course ID {course_id} not found."
    name = courses[course_id]['name']
    del courses[course_id]
    _save_courses(courses)
    return True, f"Course '{name}' deleted successfully."
