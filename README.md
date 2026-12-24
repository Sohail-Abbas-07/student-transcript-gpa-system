# Student Transcript and GPA Management System

A menu-driven Python console application for managing student records, calculating SGPA and CGPA, and printing transcripts and class reports.

## Features

- Add, view, search, update and delete students
- Search by full or partial registration number, or by name (case-insensitive)
- Credit-hour-weighted SGPA and CGPA on a 4.0 scale
- Retake handling: a failed course repeated later is replaced in the CGPA
- Academic standing: Dean's List, Good Standing, Warning and Probation
- Formatted transcripts, semester by semester
- Class report with average, highest and lowest CGPA, pass percentage and a grade histogram
- Ranked report sorted by CGPA (bubble sort)
- Input validation for names, registration numbers, courses, credit hours and marks

## Getting Started

### Requirements

Python 3.6 or later. No external libraries are needed.

### Run

```bash
git clone https://github.com/Sohail-Abbas-07/student-transcript-gpa-system.git
cd student_transcript_gpa_system
python app.py
```

On some systems, use `python3` instead of `python`.

## Menu

| Option | Action |
|:------:|--------|
| 1 | Add student |
| 2 | View all students |
| 3 | Search students |
| 4 | Update student |
| 5 | Delete student |
| 6 | Print student transcript |
| 7 | Class report |
| 8 | Sorted class report |
| 9 | Exit |

## Grading Scale

| Marks | Grade | Grade Points |
|:-----:|:-----:|:------------:|
| 85–100 | A | 4.0 |
| 80–84 | A- | 3.7 |
| 75–79 | B+ | 3.3 |
| 71–74 | B | 3.0 |
| 68–70 | B- | 2.7 |
| 64–67 | C+ | 2.3 |
| 61–63 | C | 2.0 |
| 58–60 | C- | 1.7 |
| 54–57 | D+ | 1.3 |
| 50–53 | D | 1.0 |
| 0–49 | F | 0.0 |

## Academic Rules

**SGPA** = Σ(grade points × credit hours) ÷ Σ(credit hours) for one semester.

**CGPA** is the same calculation across all semesters. If a failed course is taken again later, the earlier failed attempt is not counted. Courses are matched by name, ignoring case.

**Standing** is based on SGPA:

| Standing | Condition |
|----------|-----------|
| Dean's List | SGPA ≥ 3.5 |
| Good Standing | SGPA from 2.0 to below 3.5 |
| Warning | SGPA below 2.0 |
| Probation | SGPA below 2.0 in two consecutive semesters |

A student **passes** in the class report if their CGPA is at least 2.0.

The limits can be changed at the top of the script:

```python
LOW_GPA_LIMIT = 2.0
DEANS_LIST_GPA = 3.5
```

## Input Rules

| Field | Rule |
|-------|------|
| Registration number | `FA26-BCS-001` format: `FA` or `SP`, 2-digit year, 3 letters, 3 digits |
| Student name | Letters and spaces only |
| Semesters | 1–8 |
| Courses per semester | 1–6 |
| Course name | Letters, spaces and hyphens; no duplicates within a semester |
| Credit hours | 1–4 |
| Marks | Whole number from 0 to 100 |

## Sample Data

Four students are pre-loaded so you can try every feature right away.

| Reg. No. | Name | Semesters | CGPA | Standing |
|----------|------|:---------:|:----:|----------|
| FA26-BCS-001 | Ayesha Khan | 2 | 1.62 | Probation |
| FA26-BCS-002 | Bilal Ahmed | 2 | 1.09 | Probation |
| FA26-BCS-003 | Sara Malik | 3 | 3.08 | Good Standing |
| SP26-BSE-014 | Faizan Nawab | 2 | 4.00 | Dean's List |

To see a transcript, choose option `6` and enter `FA26-BCS-001`.

## How Data Is Stored

The program uses three parallel lists:

```python
reg_nos[i]   # registration number
names[i]     # student name
records[i]   # list of semesters -> list of courses -> [name, credit_hours, marks]
```

## Limitations

- Data is kept in memory only, so all changes are lost when the program exits.

## Author

**Sohail Abbas**

