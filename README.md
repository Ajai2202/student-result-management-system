# Student Result Management System

A Python + MySQL desktop CLI application for managing student academic results with full CRUD operations.

## Features

| Module | Operations |
|--------|-----------|
| **Students** | Add · View All · Search · Update · Delete |
| **Subjects** | Add · View All · Delete |
| **Results**  | Add · View All · Update · Delete |
| **Analytics** | Department Stats · Subject Toppers · Report Card |

## Tech Stack

- **Language** — Python 3.10+
- **Database** — MySQL 8.x
- **Connector** — `mysql-connector-python`
- **Interface** — Interactive CLI with ANSI colours

## Project Structure

```
student_result_management/
├── main.py               # Entry point
├── schema.sql            # Database + sample data
├── requirements.txt
└── src/
    ├── database.py       # Connection manager (context manager)
    ├── student_manager.py# CRUD + analytics logic
    ├── cli.py            # All interactive menus
    └── display.py        # Table printer, colours, prompt helpers
```

## Setup & Run

### 1 — Prerequisites
```bash
# Python 3.10+
python --version

# MySQL running
sudo service mysql start
```

### 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### 3 — Create the database
```bash
mysql -u root -p < schema.sql
```

### 4 — Configure credentials (optional)
```bash
export DB_HOST=localhost
export DB_PORT=3306
export DB_USER=root
export DB_PASSWORD=your_password
export DB_NAME=student_result_db
```
> Defaults: host=localhost, user=root, password="" (empty), db=student_result_db

### 5 — Run
```bash
python main.py
```

## Grading Scale

| Percentage | Grade |
|------------|-------|
| 90 – 100   | O  (Outstanding) |
| 80 – 89    | A+ (Excellent) |
| 70 – 79    | A  (Very Good) |
| 60 – 69    | B+ (Good) |
| 50 – 59    | B  (Above Average) |
| 40 – 49    | C  (Average) |
| < 40       | F  (Fail) |

## Sample Data

The schema loads 5 students, 6 subjects, and 8 result records so you can explore the system immediately.

## Author

**Ajai Kumar** — github.com/Ajai2202
