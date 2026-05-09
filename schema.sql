-- ============================================================
--  Student Result Management System - Database Schema
-- ============================================================

CREATE DATABASE IF NOT EXISTS student_result_db;
USE student_result_db;

-- Students table
CREATE TABLE IF NOT EXISTS students (
    student_id      VARCHAR(15)  PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    email           VARCHAR(120) UNIQUE NOT NULL,
    department      VARCHAR(80)  NOT NULL,
    semester        TINYINT      NOT NULL CHECK (semester BETWEEN 1 AND 8),
    date_of_joining DATE         NOT NULL,
    created_at      TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
);

-- Subjects table
CREATE TABLE IF NOT EXISTS subjects (
    subject_code    VARCHAR(10)  PRIMARY KEY,
    subject_name    VARCHAR(100) NOT NULL,
    department      VARCHAR(80)  NOT NULL,
    semester        TINYINT      NOT NULL CHECK (semester BETWEEN 1 AND 8),
    max_marks       INT          NOT NULL DEFAULT 100,
    credits         TINYINT      NOT NULL DEFAULT 3
);

-- Results table
CREATE TABLE IF NOT EXISTS results (
    result_id       INT          PRIMARY KEY AUTO_INCREMENT,
    student_id      VARCHAR(15)  NOT NULL,
    subject_code    VARCHAR(10)  NOT NULL,
    marks_obtained  DECIMAL(5,2) NOT NULL CHECK (marks_obtained >= 0),
    exam_type       ENUM('Internal', 'External', 'Practical') NOT NULL DEFAULT 'External',
    exam_date       DATE         NOT NULL,
    recorded_at     TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id)   REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (subject_code) REFERENCES subjects(subject_code) ON DELETE CASCADE,
    UNIQUE KEY unique_result (student_id, subject_code, exam_type)
);

-- ── Sample Data ─────────────────────────────────────────────

INSERT IGNORE INTO students VALUES
('CS2021001', 'Ajai Kumar',     'ajai@college.edu',    'Computer Science', 3, '2021-06-15', NOW()),
('CS2021002', 'Priya Sharma',   'priya@college.edu',   'Computer Science', 3, '2021-06-15', NOW()),
('EC2021001', 'Rahul Verma',    'rahul@college.edu',   'Electronics',      3, '2021-06-15', NOW()),
('ME2022001', 'Sneha Patel',    'sneha@college.edu',   'Mechanical',       1, '2022-06-20', NOW()),
('CS2022001', 'Arjun Singh',    'arjun@college.edu',   'Computer Science', 1, '2022-06-20', NOW());

INSERT IGNORE INTO subjects VALUES
('CS301', 'Data Structures',        'Computer Science', 3, 100, 4),
('CS302', 'Database Management',    'Computer Science', 3, 100, 4),
('CS303', 'Operating Systems',      'Computer Science', 3, 100, 3),
('EC301', 'Digital Electronics',    'Electronics',      3, 100, 4),
('ME101', 'Engineering Mechanics',  'Mechanical',       1, 100, 3),
('CS101', 'Programming in C',       'Computer Science', 1, 100, 4);

INSERT IGNORE INTO results (student_id, subject_code, marks_obtained, exam_type, exam_date) VALUES
('CS2021001', 'CS301', 88.5, 'External', '2022-11-20'),
('CS2021001', 'CS302', 91.0, 'External', '2022-11-22'),
('CS2021001', 'CS303', 76.5, 'External', '2022-11-24'),
('CS2021002', 'CS301', 72.0, 'External', '2022-11-20'),
('CS2021002', 'CS302', 85.5, 'External', '2022-11-22'),
('CS2021002', 'CS303', 69.0, 'External', '2022-11-24'),
('EC2021001', 'EC301', 80.0, 'External', '2022-11-20'),
('CS2022001', 'CS101', 94.0, 'External', '2023-11-18');
