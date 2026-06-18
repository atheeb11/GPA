"""
Academic Records Management System
Console-based application using Python packages and modules.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from students import add_student, get_student, list_students, delete_student
from courses import add_course, get_course, list_courses, delete_course
from grades import add_grade, get_grades_by_student, calculate_gpa
from reports import generate_student_report, generate_course_report, generate_full_report



def pause():
    input("\nPress Enter to continue...")


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def menu_students():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("  1. Add Student")
        print("  2. View Student")
        print("  3. List All Students")
        print("  4. Delete Student")
        print("  0. Back")
        choice = input("Select: ").strip()

        if choice == '1':
            sid   = input("Student ID (e.g. STU001): ").strip()
            name  = input("Full Name               : ").strip()
            email = input("Email                   : ").strip()
            ok, msg = add_student(sid, name, email)
            print(f"{'✔' if ok else '✘'} {msg}")
            pause()

        elif choice == '2':
            sid = input("Student ID: ").strip()
            s = get_student(sid)
            if s:
                print(f"\n  ID    : {s['id']}")
                print(f"  Name  : {s['name']}")
                print(f"  Email : {s['email']}")
            else:
                print(f"✘ Student {sid} not found.")
            pause()

        elif choice == '3':
            students = list_students()
            if students:
                print(f"\n  {'ID':<8} {'Name':<22} {'Email'}")
                print("  " + "-" * 50)
                for s in students:
                    print(f"  {s['id']:<8} {s['name']:<22} {s['email']}")
            else:
                print("  No students found.")
            pause()

        elif choice == '4':
            sid = input("Student ID to delete: ").strip()
            confirm = input(f"Delete {sid}? (y/n): ").strip().lower()
            if confirm == 'y':
                ok, msg = delete_student(sid)
                print(f"{'✔' if ok else '✘'} {msg}")
            else:
                print("Cancelled.")
            pause()

        elif choice == '0':
            break

def menu_courses():
    while True:
        print("\n===== COURSE MANAGEMENT =====")
        print("  1. Add Course")
        print("  2. View Course")
        print("  3. List All Courses")
        print("  4. Delete Course")
        print("  0. Back")
        choice = input("Select: ").strip()

        if choice == '1':
            cid  = input("Course ID (e.g. CS101): ").strip()
            name = input("Course Name           : ").strip()
            try:
                credits = int(input("Credits               : ").strip())
            except ValueError:
                print("✘ Credits must be a number.")
                pause()
                continue
            ok, msg = add_course(cid, name, credits)
            print(f"{'✔' if ok else '✘'} {msg}")
            pause()

        elif choice == '2':
            cid = input("Course ID: ").strip()
            c = get_course(cid)
            if c:
                print(f"\n  ID      : {c['id']}")
                print(f"  Name    : {c['name']}")
                print(f"  Credits : {c['credits']}")
            else:
                print(f"✘ Course {cid} not found.")
            pause()

        elif choice == '3':
            courses = list_courses()
            if courses:
                print(f"\n  {'ID':<10} {'Name':<25} {'Credits'}")
                print("  " + "-" * 45)
                for c in courses:
                    print(f"  {c['id']:<10} {c['name']:<25} {c['credits']}")
            else:
                print("  No courses found.")
            pause()

        elif choice == '4':
            cid = input("Course ID to delete: ").strip()
            confirm = input(f"Delete {cid}? (y/n): ").strip().lower()
            if confirm == 'y':
                ok, msg = delete_course(cid)
                print(f"{'✔' if ok else '✘'} {msg}")
            else:
                print("Cancelled.")
            pause()

        elif choice == '0':
            break


def menu_grades():
    while True:
        print("\n===== GRADE MANAGEMENT =====")
        print("  1. Record Grade")
        print("  2. View Student Grades")
        print("  0. Back")
        choice = input("Select: ").strip()

        if choice == '1':
            sid   = input("Student ID : ").strip()
            cid   = input("Course ID  : ").strip()
            grade = input("Grade (A-E): ").strip()
            ok, msg = add_grade(sid, cid, grade)
            print(f"{'✔' if ok else '✘'} {msg}")
            pause()

        elif choice == '2':
            sid = input("Student ID: ").strip()
            grades = get_grades_by_student(sid)
            courses = {c['id']: c for c in list_courses()}
            if grades:
                gpa = calculate_gpa(sid, courses)
                print(f"\n  {'Course':<20} {'Grade'}")
                print("  " + "-" * 30)
                for g in grades:
                    course = courses.get(g['course_id'])
                    cname = course['name'] if course else g['course_id']
                    print(f"  {cname:<20} {g['grade']}")
                print(f"\n  GPA: {gpa if gpa is not None else 'N/A'}")
            else:
                print(f"  No grades found for {sid}.")
            pause()

        elif choice == '0':
            break

def menu_reports():
    while True:
        print("\n===== REPORTS =====")
        print("  1. Student Transcript")
        print("  2. Course Report")
        print("  3. Full Academic Summary")
        print("  0. Back")
        choice = input("Select: ").strip()

        if choice == '1':
            sid = input("Student ID: ").strip()
            print()
            print(generate_student_report(sid))
            pause()

        elif choice == '2':
            cid = input("Course ID: ").strip()
            print()
            print(generate_course_report(cid))
            pause()

        elif choice == '3':
            print()
            print(generate_full_report())
            pause()

        elif choice == '0':
            break


def seed_demo_data():
    """Populate the system with sample data for demonstration."""
    
    add_student("STU001", "Atheeb Nusri", "atheeb@example.com")
    add_student("STU002", "Fathima Nusra", "fathima@example.com")
    add_student("STU003", "Ahmad Rizky", "ahmad@example.com")


 
    add_course("CS101", "Database Systems", 3)
    add_course("CS102", "Operating Systems", 3)
    add_course("CS103", "Software Project", 4)
    add_course("CS104", "Informatics Basics", 2)

   
    add_grade("STU001", "CS101", "A")
    add_grade("STU001", "CS102", "B")
    add_grade("STU001", "CS103", "A")
    add_grade("STU002", "CS101", "B")
    add_grade("STU002", "CS104", "A")
    add_grade("STU003", "CS102", "C")
    add_grade("STU003", "CS103", "B")
    print("✔ Demo data loaded.")


def main():
    while True:
        print("\n" + "=" * 50)
        print("   ACADEMIC RECORDS MANAGEMENT SYSTEM")
        print("   Nusa Putra University")
        print("=" * 50)
        print("  1. Student Management")
        print("  2. Course Management")
        print("  3. Grade Management")
        print("  4. Reports")
        print("  5. Load Demo Data")
        print("  0. Exit")
        print("=" * 50)
        choice = input("Select option: ").strip()

        if choice == '1':
            menu_students()
        elif choice == '2':
            menu_courses()
        elif choice == '3':
            menu_grades()
        elif choice == '4':
            menu_reports()
        elif choice == '5':
            seed_demo_data()
            pause()
        elif choice == '0':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid option. Try again.")


if __name__ == '__main__':
    main()
