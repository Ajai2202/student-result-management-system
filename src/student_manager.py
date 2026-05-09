"""
student_manager.py — CRUD operations for Students, Subjects, and Results.
"""
from __future__ import annotations
from datetime import date
from mysql.connector import Error
from src.database import DatabaseManager


class StudentManager:
    """Full CRUD for the students table."""

    def __init__(self, db: DatabaseManager):
        self.db = db

    # ── Create ────────────────────────────────────────────────────────────────

    def add_student(self, student_id: str, name: str, email: str,
                    department: str, semester: int,
                    date_of_joining: str) -> bool:
        sql = """
            INSERT INTO students (student_id, name, email, department, semester, date_of_joining)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            rows = self.db.execute_dml(sql, (student_id, name, email, department, semester, date_of_joining))
            return rows > 0
        except Error as e:
            print(f"  [ERROR] Add student failed: {e}")
            return False

    # ── Read ──────────────────────────────────────────────────────────────────

    def get_all_students(self) -> list[dict]:
        return self.db.execute_query("SELECT * FROM students ORDER BY student_id")

    def get_student(self, student_id: str) -> dict | None:
        rows = self.db.execute_query(
            "SELECT * FROM students WHERE student_id = %s", (student_id,))
        return rows[0] if rows else None

    def search_students(self, keyword: str) -> list[dict]:
        like = f"%{keyword}%"
        return self.db.execute_query(
            "SELECT * FROM students WHERE name LIKE %s OR student_id LIKE %s OR department LIKE %s",
            (like, like, like))

    # ── Update ────────────────────────────────────────────────────────────────

    def update_student(self, student_id: str, name: str, email: str,
                       department: str, semester: int) -> bool:
        sql = """
            UPDATE students SET name=%s, email=%s, department=%s, semester=%s
            WHERE student_id=%s
        """
        try:
            return self.db.execute_dml(sql, (name, email, department, semester, student_id)) > 0
        except Error as e:
            print(f"  [ERROR] Update student failed: {e}")
            return False

    # ── Delete ────────────────────────────────────────────────────────────────

    def delete_student(self, student_id: str) -> bool:
        try:
            return self.db.execute_dml(
                "DELETE FROM students WHERE student_id=%s", (student_id,)) > 0
        except Error as e:
            print(f"  [ERROR] Delete student failed: {e}")
            return False


# ─────────────────────────────────────────────────────────────────────────────


class SubjectManager:
    """Full CRUD for the subjects table."""

    def __init__(self, db: DatabaseManager):
        self.db = db

    def add_subject(self, code: str, name: str, dept: str,
                    semester: int, max_marks: int, credits: int) -> bool:
        sql = """
            INSERT INTO subjects (subject_code, subject_name, department, semester, max_marks, credits)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            return self.db.execute_dml(sql, (code, name, dept, semester, max_marks, credits)) > 0
        except Error as e:
            print(f"  [ERROR] Add subject failed: {e}")
            return False

    def get_all_subjects(self) -> list[dict]:
        return self.db.execute_query("SELECT * FROM subjects ORDER BY subject_code")

    def get_subject(self, code: str) -> dict | None:
        rows = self.db.execute_query(
            "SELECT * FROM subjects WHERE subject_code = %s", (code,))
        return rows[0] if rows else None

    def delete_subject(self, code: str) -> bool:
        try:
            return self.db.execute_dml(
                "DELETE FROM subjects WHERE subject_code=%s", (code,)) > 0
        except Error as e:
            print(f"  [ERROR] Delete subject failed: {e}")
            return False


# ─────────────────────────────────────────────────────────────────────────────


class ResultManager:
    """Full CRUD for the results table + analytics."""

    def __init__(self, db: DatabaseManager):
        self.db = db

    # ── Create ────────────────────────────────────────────────────────────────

    def add_result(self, student_id: str, subject_code: str,
                   marks: float, exam_type: str, exam_date: str) -> bool:
        sql = """
            INSERT INTO results (student_id, subject_code, marks_obtained, exam_type, exam_date)
            VALUES (%s, %s, %s, %s, %s)
        """
        try:
            return self.db.execute_dml(sql, (student_id, subject_code, marks, exam_type, exam_date)) > 0
        except Error as e:
            print(f"  [ERROR] Add result failed: {e}")
            return False

    # ── Read ──────────────────────────────────────────────────────────────────

    def get_student_results(self, student_id: str) -> list[dict]:
        sql = """
            SELECT r.result_id, s.name AS student_name, r.student_id,
                   sub.subject_name, sub.subject_code,
                   r.marks_obtained, sub.max_marks,
                   ROUND(r.marks_obtained / sub.max_marks * 100, 2) AS percentage,
                   r.exam_type, r.exam_date
            FROM results r
            JOIN students s   ON r.student_id   = s.student_id
            JOIN subjects sub ON r.subject_code = sub.subject_code
            WHERE r.student_id = %s
            ORDER BY sub.subject_name
        """
        return self.db.execute_query(sql, (student_id,))

    def get_all_results(self) -> list[dict]:
        sql = """
            SELECT r.result_id, s.name AS student_name, r.student_id,
                   sub.subject_name, sub.subject_code,
                   r.marks_obtained, sub.max_marks,
                   ROUND(r.marks_obtained / sub.max_marks * 100, 2) AS percentage,
                   r.exam_type, r.exam_date
            FROM results r
            JOIN students s   ON r.student_id   = s.student_id
            JOIN subjects sub ON r.subject_code = sub.subject_code
            ORDER BY s.name, sub.subject_name
        """
        return self.db.execute_query(sql)

    def get_result_by_id(self, result_id: int) -> dict | None:
        rows = self.db.execute_query(
            "SELECT * FROM results WHERE result_id = %s", (result_id,))
        return rows[0] if rows else None

    # ── Update ────────────────────────────────────────────────────────────────

    def update_result(self, result_id: int, marks: float, exam_date: str) -> bool:
        sql = "UPDATE results SET marks_obtained=%s, exam_date=%s WHERE result_id=%s"
        try:
            return self.db.execute_dml(sql, (marks, exam_date, result_id)) > 0
        except Error as e:
            print(f"  [ERROR] Update result failed: {e}")
            return False

    # ── Delete ────────────────────────────────────────────────────────────────

    def delete_result(self, result_id: int) -> bool:
        try:
            return self.db.execute_dml(
                "DELETE FROM results WHERE result_id=%s", (result_id,)) > 0
        except Error as e:
            print(f"  [ERROR] Delete result failed: {e}")
            return False

    # ── Analytics ─────────────────────────────────────────────────────────────

    def get_student_report(self, student_id: str) -> dict:
        """Compute aggregate stats for one student."""
        rows = self.get_student_results(student_id)
        if not rows:
            return {}
        total   = sum(r["marks_obtained"] for r in rows)
        max_t   = sum(r["max_marks"]      for r in rows)
        pct     = round(total / max_t * 100, 2) if max_t else 0
        grade   = _grade(pct)
        return {
            "student_id":   student_id,
            "student_name": rows[0]["student_name"],
            "subjects":     len(rows),
            "total_marks":  total,
            "max_marks":    max_t,
            "percentage":   pct,
            "grade":        grade,
            "result":       "PASS" if pct >= 40 else "FAIL",
            "details":      rows,
        }

    def get_subject_toppers(self, subject_code: str) -> list[dict]:
        sql = """
            SELECT s.name AS student_name, r.student_id,
                   r.marks_obtained,
                   ROUND(r.marks_obtained / sub.max_marks * 100, 2) AS percentage
            FROM results r
            JOIN students s   ON r.student_id   = s.student_id
            JOIN subjects sub ON r.subject_code = sub.subject_code
            WHERE r.subject_code = %s
            ORDER BY r.marks_obtained DESC
            LIMIT 10
        """
        return self.db.execute_query(sql, (subject_code,))

    def get_department_stats(self) -> list[dict]:
        sql = """
            SELECT s.department,
                   COUNT(DISTINCT r.student_id) AS students,
                   ROUND(AVG(r.marks_obtained / sub.max_marks * 100), 2) AS avg_percentage,
                   ROUND(MAX(r.marks_obtained / sub.max_marks * 100), 2) AS highest,
                   ROUND(MIN(r.marks_obtained / sub.max_marks * 100), 2) AS lowest
            FROM results r
            JOIN students s   ON r.student_id   = s.student_id
            JOIN subjects sub ON r.subject_code = sub.subject_code
            GROUP BY s.department
            ORDER BY avg_percentage DESC
        """
        return self.db.execute_query(sql)


# ── Helpers ───────────────────────────────────────────────────────────────────

def _grade(pct: float) -> str:
    if pct >= 90: return "O  (Outstanding)"
    if pct >= 80: return "A+ (Excellent)"
    if pct >= 70: return "A  (Very Good)"
    if pct >= 60: return "B+ (Good)"
    if pct >= 50: return "B  (Above Average)"
    if pct >= 40: return "C  (Average)"
    return          "F  (Fail)"
