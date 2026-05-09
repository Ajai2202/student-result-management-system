"""
display.py — Pretty-print tables and banners in the terminal.
"""
from __future__ import annotations

# ── ANSI colour codes ────────────────────────────────────────────────────────
RESET  = "\033[0m"
BOLD   = "\033[1m"
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BLUE   = "\033[94m"
PURPLE = "\033[95m"
DIM    = "\033[2m"


def banner():
    print(f"""
{CYAN}{BOLD}
╔══════════════════════════════════════════════════════╗
║       STUDENT RESULT MANAGEMENT SYSTEM  v1.0        ║
║            Developed by Ajai Kumar                  ║
╚══════════════════════════════════════════════════════╝
{RESET}""")


def section(title: str):
    width = 56
    pad   = (width - len(title) - 2) // 2
    print(f"\n{BLUE}{BOLD}{'─'*pad} {title} {'─'*pad}{RESET}\n")


def success(msg: str):
    print(f"\n  {GREEN}✔  {msg}{RESET}")


def error(msg: str):
    print(f"\n  {RED}✘  {msg}{RESET}")


def warning(msg: str):
    print(f"\n  {YELLOW}⚠  {msg}{RESET}")


def info(msg: str):
    print(f"  {DIM}{msg}{RESET}")


def prompt(label: str, default: str = "") -> str:
    hint = f" [{default}]" if default else ""
    val  = input(f"  {BOLD}{label}{hint}: {RESET}").strip()
    return val if val else default


def confirm(question: str) -> bool:
    ans = input(f"\n  {YELLOW}{question} (y/n): {RESET}").strip().lower()
    return ans == "y"


# ── Table renderer ───────────────────────────────────────────────────────────

def print_table(rows: list[dict], columns: list[tuple[str, str, int]] | None = None):
    """
    rows    : list of dicts
    columns : [(header, key, width), ...]  — auto-detected if None
    """
    if not rows:
        warning("No records found.")
        return

    if columns is None:
        keys    = list(rows[0].keys())
        columns = [(k.replace("_", " ").upper(), k, max(len(k)+2, 14)) for k in keys]

    # Header
    header = "  " + "  ".join(f"{BOLD}{CYAN}{h:<{w}}{RESET}" for h, _, w in columns)
    divider = "  " + "  ".join("─" * w for _, _, w in columns)
    print(header)
    print(divider)

    # Rows
    for row in rows:
        line_parts = []
        for _, key, width in columns:
            val = str(row.get(key, "—"))
            # Colour certain values
            if val in ("PASS",):
                val = f"{GREEN}{val:<{width}}{RESET}"
            elif val in ("FAIL",):
                val = f"{RED}{val:<{width}}{RESET}"
            else:
                val = f"{val:<{width}}"
            line_parts.append(val)
        print("  " + "  ".join(line_parts))

    print(f"\n  {DIM}Total: {len(rows)} record(s){RESET}\n")


# ── Result report card ───────────────────────────────────────────────────────

def print_report_card(report: dict):
    if not report:
        warning("No results found for this student.")
        return

    clr = GREEN if report["result"] == "PASS" else RED
    print(f"""
{BOLD}{'═'*58}
  RESULT REPORT CARD
{'═'*58}{RESET}
  {BOLD}Student Name :{RESET}  {report['student_name']}
  {BOLD}Student ID   :{RESET}  {report['student_id']}
  {BOLD}Subjects     :{RESET}  {report['subjects']}
  {BOLD}Total Marks  :{RESET}  {report['total_marks']} / {report['max_marks']}
  {BOLD}Percentage   :{RESET}  {report['percentage']}%
  {BOLD}Grade        :{RESET}  {PURPLE}{report['grade']}{RESET}
  {BOLD}Result       :{RESET}  {clr}{BOLD}{report['result']}{RESET}
{BOLD}{'─'*58}{RESET}""")

    cols = [
        ("Subject",      "subject_name",  25),
        ("Code",         "subject_code",   8),
        ("Marks",        "marks_obtained",  7),
        ("Max",          "max_marks",       5),
        ("%",            "percentage",      7),
        ("Type",         "exam_type",      10),
    ]
    print_table(report["details"], cols)
