"""
cli.py — All interactive menus for the Student Result Management System.
"""
from __future__ import annotations
from datetime import date
from src.display  import (section, success, error, warning, info,
                           prompt, confirm, print_table, print_report_card, BOLD, RESET, CYAN, YELLOW)
from src.student_manager import StudentManager, SubjectManager, ResultManager


# ── Validation helpers ────────────────────────────────────────────────────────

def _require(label: str, validator=None, hint: str = "") -> str:
    while True:
        val = prompt(label)
        if not val:
            warning("This field is required.")
            continue
        if validator and not validator(val):
            warning(hint)
            continue
        return val


def _require_float(label: str, lo: float = 0, hi: float = 100) -> float:
    while True:
        try:
            val = float(prompt(label))
            if lo <= val <= hi:
                return val
            warning(f"Value must be between {lo} and {hi}.")
        except ValueError:
            warning("Enter a valid number.")


def _require_int(label: str, lo: int = 1, hi: int = 100) -> int:
    while True:
        try:
            val = int(prompt(label))
            if lo <= val <= hi:
                return val
            warning(f"Value must be between {lo} and {hi}.")
        except ValueError:
            warning("Enter a valid integer.")


def _require_date(label: str) -> str:
    while True:
        val = prompt(label, default=str(date.today()))
        try:
            date.fromisoformat(val)
            return val
        except ValueError:
            warning("Use format YYYY-MM-DD.")


def _choice(options: list[str]) -> str:
    for i, opt in enumerate(options, 1):
        print(f"    {BOLD}{i}.{RESET} {opt}")
    while True:
        try:
            idx = int(prompt("Choose")) - 1
            if 0 <= idx < len(options):
                return options[idx]
            warning("Invalid choice.")
        except ValueError:
            warning("Enter a number.")


# ─────────────────────────────────────────────────────────────────────────────
#  Student Menu
# ─────────────────────────────────────────────────────────────────────────────

def student_menu(sm: StudentManager):
    while True:
        section("STUDENT MANAGEMENT")
        print(f"  {BOLD}1.{RESET} View All Students")
        print(f"  {BOLD}2.{RESET} Search Student")
        print(f"  {BOLD}3.{RESET} Add Student")
        print(f"  {BOLD}4.{RESET} Update Student")
        print(f"  {BOLD}5.{RESET} Delete Student")
        print(f"  {BOLD}0.{RESET} Back to Main Menu")

        choice = prompt("\n  Enter choice")

        if choice == "1":
            section("ALL STUDENTS")
            rows = sm.get_all_students()
            cols = [
                ("Student ID",   "student_id",      12),
                ("Name",         "name",             20),
                ("Department",   "department",       18),
                ("Semester",     "semester",          8),
                ("Email",        "email",            25),
                ("Joined",       "date_of_joining",  12),
            ]
            print_table(rows, cols)

        elif choice == "2":
            keyword = _require("Search keyword")
            rows = sm.search_students(keyword)
            cols = [
                ("Student ID", "student_id",   12),
                ("Name",       "name",          20),
                ("Department", "department",    18),
                ("Semester",   "semester",       8),
            ]
            print_table(rows, cols)

        elif choice == "3":
            section("ADD STUDENT")
            sid   = _require("Student ID  (e.g. CS2024001)")
            name  = _require("Full Name")
            email = _require("Email")
            dept  = _require("Department  (e.g. Computer Science)")
            sem   = _require_int("Semester", 1, 8)
            doj   = _require_date("Date of Joining (YYYY-MM-DD)")
            if sm.add_student(sid, name, email, dept, sem, doj):
                success(f"Student '{name}' added successfully!")
            else:
                error("Failed to add student. Check for duplicate ID / email.")

        elif choice == "4":
            section("UPDATE STUDENT")
            sid = _require("Student ID to update")
            stu = sm.get_student(sid)
            if not stu:
                error("Student not found.")
                continue
            info(f"Editing: {stu['name']} ({stu['student_id']})")
            name  = prompt("New Name",       default=stu["name"])
            email = prompt("New Email",      default=stu["email"])
            dept  = prompt("New Department", default=stu["department"])
            sem   = _require_int("New Semester (1-8)", 1, 8)
            if confirm("Save changes?"):
                if sm.update_student(sid, name, email, dept, sem):
                    success("Student updated.")
                else:
                    error("Update failed.")

        elif choice == "5":
            section("DELETE STUDENT")
            sid = _require("Student ID to delete")
            stu = sm.get_student(sid)
            if not stu:
                error("Student not found.")
                continue
            if confirm(f"Delete '{stu['name']}' and ALL their results?"):
                if sm.delete_student(sid):
                    success("Student deleted.")
                else:
                    error("Delete failed.")

        elif choice == "0":
            break
        else:
            warning("Invalid option.")


# ─────────────────────────────────────────────────────────────────────────────
#  Subject Menu
# ─────────────────────────────────────────────────────────────────────────────

def subject_menu(sub_mgr: SubjectManager):
    while True:
        section("SUBJECT MANAGEMENT")
        print(f"  {BOLD}1.{RESET} View All Subjects")
        print(f"  {BOLD}2.{RESET} Add Subject")
        print(f"  {BOLD}3.{RESET} Delete Subject")
        print(f"  {BOLD}0.{RESET} Back to Main Menu")

        choice = prompt("\n  Enter choice")

        if choice == "1":
            section("ALL SUBJECTS")
            rows = sub_mgr.get_all_subjects()
            cols = [
                ("Code",        "subject_code",  10),
                ("Subject",     "subject_name",  25),
                ("Department",  "department",    18),
                ("Semester",    "semester",       8),
                ("Max Marks",   "max_marks",      9),
                ("Credits",     "credits",        7),
            ]
            print_table(rows, cols)

        elif choice == "2":
            section("ADD SUBJECT")
            code    = _require("Subject Code  (e.g. CS401)")
            name    = _require("Subject Name")
            dept    = _require("Department")
            sem     = _require_int("Semester", 1, 8)
            max_m   = _require_int("Max Marks", 1, 200)
            credits = _require_int("Credits", 1, 6)
            if sub_mgr.add_subject(code, name, dept, sem, max_m, credits):
                success(f"Subject '{name}' added.")
            else:
                error("Failed — duplicate code?")

        elif choice == "3":
            section("DELETE SUBJECT")
            code = _require("Subject Code to delete")
            sub  = sub_mgr.get_subject(code)
            if not sub:
                error("Subject not found.")
                continue
            if confirm(f"Delete '{sub['subject_name']}'? This removes linked results too."):
                if sub_mgr.delete_subject(code):
                    success("Subject deleted.")
                else:
                    error("Delete failed.")

        elif choice == "0":
            break
        else:
            warning("Invalid option.")


# ─────────────────────────────────────────────────────────────────────────────
#  Results Menu
# ─────────────────────────────────────────────────────────────────────────────

def results_menu(rm: ResultManager):
    while True:
        section("RESULT MANAGEMENT")
        print(f"  {BOLD}1.{RESET} View All Results")
        print(f"  {BOLD}2.{RESET} Student Report Card")
        print(f"  {BOLD}3.{RESET} Add Result")
        print(f"  {BOLD}4.{RESET} Update Result")
        print(f"  {BOLD}5.{RESET} Delete Result")
        print(f"  {BOLD}0.{RESET} Back to Main Menu")

        choice = prompt("\n  Enter choice")

        if choice == "1":
            section("ALL RESULTS")
            rows = rm.get_all_results()
            cols = [
                ("ID",      "result_id",     4),
                ("Student", "student_name", 18),
                ("Sid",     "student_id",   12),
                ("Subject", "subject_name", 22),
                ("Marks",   "marks_obtained", 7),
                ("Max",     "max_marks",      5),
                ("%",       "percentage",     6),
                ("Type",    "exam_type",      9),
            ]
            print_table(rows, cols)

        elif choice == "2":
            section("REPORT CARD")
            sid    = _require("Student ID")
            report = rm.get_student_report(sid)
            print_report_card(report)

        elif choice == "3":
            section("ADD RESULT")
            sid      = _require("Student ID")
            subcode  = _require("Subject Code")
            marks    = _require_float("Marks Obtained", 0, 200)
            print(f"\n  {BOLD}Exam Type:{RESET}")
            etype    = _choice(["Internal", "External", "Practical"])
            edate    = _require_date("Exam Date (YYYY-MM-DD)")
            if rm.add_result(sid, subcode, marks, etype, edate):
                success("Result recorded!")
            else:
                error("Failed — check student/subject IDs or duplicate entry.")

        elif choice == "4":
            section("UPDATE RESULT")
            rid = _require_int("Result ID to update", 1, 99999)
            row = rm.get_result_by_id(rid)
            if not row:
                error("Result not found.")
                continue
            info(f"Current marks: {row['marks_obtained']}  Date: {row['exam_date']}")
            marks = _require_float("New Marks", 0, 200)
            edate = _require_date("New Exam Date")
            if confirm("Save changes?"):
                if rm.update_result(rid, marks, edate):
                    success("Result updated.")
                else:
                    error("Update failed.")

        elif choice == "5":
            section("DELETE RESULT")
            rid = _require_int("Result ID to delete", 1, 99999)
            if confirm(f"Delete result #{rid}?"):
                if rm.delete_result(rid):
                    success("Result deleted.")
                else:
                    error("Delete failed.")

        elif choice == "0":
            break
        else:
            warning("Invalid option.")


# ─────────────────────────────────────────────────────────────────────────────
#  Analytics Menu
# ─────────────────────────────────────────────────────────────────────────────

def analytics_menu(rm: ResultManager):
    while True:
        section("ANALYTICS & REPORTS")
        print(f"  {BOLD}1.{RESET} Department-wise Statistics")
        print(f"  {BOLD}2.{RESET} Subject Toppers")
        print(f"  {BOLD}0.{RESET} Back to Main Menu")

        choice = prompt("\n  Enter choice")

        if choice == "1":
            section("DEPARTMENT STATISTICS")
            rows = rm.get_department_stats()
            cols = [
                ("Department",   "department",    20),
                ("Students",     "students",       8),
                ("Avg %",        "avg_percentage", 8),
                ("Highest %",    "highest",        9),
                ("Lowest %",     "lowest",         8),
            ]
            print_table(rows, cols)

        elif choice == "2":
            section("SUBJECT TOPPERS")
            code = _require("Subject Code")
            rows = rm.get_subject_toppers(code)
            cols = [
                ("Student",   "student_name", 22),
                ("ID",        "student_id",   12),
                ("Marks",     "marks_obtained", 7),
                ("%",         "percentage",    7),
            ]
            print_table(rows, cols)

        elif choice == "0":
            break
        else:
            warning("Invalid option.")
