"""
main.py — Entry point for the Student Result Management System.

Usage:
    python main.py

Environment variables (optional — override defaults):
    DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
"""
import sys
import os

# Allow imports from project root
sys.path.insert(0, os.path.dirname(__file__))

from src.database        import DatabaseManager
from src.student_manager import StudentManager, SubjectManager, ResultManager
from src.display         import (banner, section, success, error, warning,
                                  prompt, BOLD, RESET, CYAN, YELLOW, GREEN)
from src.cli             import student_menu, subject_menu, results_menu, analytics_menu


# ─────────────────────────────────────────────────────────────────────────────

def main():
    banner()

    db = DatabaseManager()
    print("  Connecting to MySQL database…", end=" ", flush=True)
    if not db.connect():
        error("Unable to connect to the database.")
        print(f"""
  {YELLOW}Troubleshooting tips:{RESET}
  • Make sure MySQL is running:  sudo service mysql start
  • Set credentials via env vars:
        export DB_USER=root
        export DB_PASSWORD=your_password
  • Run the schema first:  mysql -u root -p < schema.sql
""")
        sys.exit(1)
    success("Connected!")

    sm      = StudentManager(db)
    sub_mgr = SubjectManager(db)
    rm      = ResultManager(db)

    try:
        while True:
            section("MAIN MENU")
            print(f"  {BOLD}1.{RESET} Student Management")
            print(f"  {BOLD}2.{RESET} Subject Management")
            print(f"  {BOLD}3.{RESET} Result Management")
            print(f"  {BOLD}4.{RESET} Analytics & Reports")
            print(f"  {BOLD}0.{RESET} Exit")

            choice = prompt("\n  Enter choice")

            if   choice == "1": student_menu(sm)
            elif choice == "2": subject_menu(sub_mgr)
            elif choice == "3": results_menu(rm)
            elif choice == "4": analytics_menu(rm)
            elif choice == "0":
                print(f"\n  {CYAN}Thank you for using SRMS. Goodbye!{RESET}\n")
                break
            else:
                warning("Invalid option. Enter 0-4.")

    except KeyboardInterrupt:
        print(f"\n\n  {YELLOW}Interrupted. Goodbye!{RESET}\n")
    finally:
        db.disconnect()


if __name__ == "__main__":
    main()
