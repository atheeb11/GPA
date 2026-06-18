"""Report generation: student transcripts, course rosters, full summaries."""

from grades.grade_manager import get_grades_by_student, get_grades_by_course, calculate_gpa, GRADE_POINTS
from students.student_manager import get_student, list_students
from courses.course_manager import get_course, list_courses


def _divider(char='=', width=50):
    return char * width


def generate_student_report(student_id: str) -> str:
    """Generate a transcript for a single student."""
    student = get_student(student_id)
    if not student:
        return f"[ERROR] Student {student_id} not found."

    grades = get_grades_by_student(student_id)
    courses = {c['id']: c for c in list_courses()}
    gpa = calculate_gpa(student_id, courses)

    lines = [
        _divider(),
        f"  STUDENT TRANSCRIPT",
        _divider(),
        f"  Name    : {student['name']}",
        f"  ID      : {student['id']}",
        f"  Email   : {student['email']}",
        _divider('-'),
        f"  {'Course':<20} {'Credits':<10} {'Grade':<8} {'Points'}",
        _divider('-'),
    ]
    if grades:
        for g in grades:
            course = courses.get(g['course_id'])
            if course:
                pts = GRADE_POINTS[g['grade']] * course['credits']
                lines.append(f"  {course['name']:<20} {course['credits']:<10} {g['grade']:<8} {pts:.1f}")
            else:
                lines.append(f"  {g['course_id']:<20} {'N/A':<10} {g['grade']:<8} -")
        lines.append(_divider('-'))
        lines.append(f"  GPA: {gpa if gpa is not None else 'N/A'}")
    else:
        lines.append("  No grades recorded.")

    lines.append(_divider())
    return '\n'.join(lines)


def generate_course_report(course_id: str) -> str:
    """Generate a roster and grade distribution for a course."""
    course = get_course(course_id)
    if not course:
        return f"[ERROR] Course {course_id} not found."

    grade_records = get_grades_by_course(course_id)

    lines = [
        _divider(),
        f"  COURSE REPORT",
        _divider(),
        f"  Course  : {course['name']}",
        f"  ID      : {course['id']}",
        f"  Credits : {course['credits']}",
        _divider('-'),
        f"  {'Student ID':<12} {'Name':<20} {'Grade'}",
        _divider('-'),
    ]
    if grade_records:
        for g in grade_records:
            student = get_student(g['student_id'])
            name = student['name'] if student else 'Unknown'
            lines.append(f"  {g['student_id']:<12} {name:<20} {g['grade']}")
        dist = {}
        for g in grade_records:
            dist[g['grade']] = dist.get(g['grade'], 0) + 1
        lines.append(_divider('-'))
        lines.append("  Grade Distribution: " + ', '.join(f"{k}:{v}" for k, v in sorted(dist.items())))
    else:
        lines.append("  No students enrolled.")

    lines.append(_divider())
    return '\n'.join(lines)


def generate_full_report() -> str:
    """Summary report of all students and their GPAs."""
    students = list_students()
    courses = {c['id']: c for c in list_courses()}

    lines = [
        _divider(),
        f"  FULL ACADEMIC SUMMARY",
        _divider(),
        f"  Total Students : {len(students)}",
        f"  Total Courses  : {len(courses)}",
        _divider('-'),
        f"  {'ID':<8} {'Name':<22} {'GPA'}",
        _divider('-'),
    ]
    if students:
        for s in students:
            gpa = calculate_gpa(s['id'], courses)
            gpa_str = f"{gpa:.2f}" if gpa is not None else "No grades"
            lines.append(f"  {s['id']:<8} {s['name']:<22} {gpa_str}")
    else:
        lines.append("  No students on record.")

    lines.append(_divider())
    return '\n'.join(lines)
