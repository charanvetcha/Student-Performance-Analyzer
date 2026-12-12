# Student Performance Analyzer

A beginner-friendly Python project that stores student marks and attendance in an SQLite database and generates a simple performance report.

## Features

- Add student records
- View all students
- Search students by name
- Update and delete student records
- Calculate class average and average attendance
- Identify the top performer
- Export student records to a CSV file

## Technologies

- Python 3
- SQLite (`sqlite3`)
- CSV module

No external Python packages are required.

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

The program automatically creates `students.db` the first time it runs.

## Example data

You can try adding sample records such as:

| Name | Python marks | SQL marks | Attendance |
|---|---:|---:|---:|
| Arun | 85 | 78 | 92 |
| Priya | 91 | 88 | 96 |
| Kiran | 72 | 80 | 85 |

## Project structure

```text
student-performance-analyzer/
├── main.py
├── README.md
└── .gitignore
```

The database and exported CSV are created when you run the program; they are not required in the repository.

## Concepts demonstrated

- Variables, input and output
- Functions and loops
- Conditional statements
- Exception handling
- SQL `CREATE`, `INSERT`, `SELECT`, `UPDATE` and `DELETE`
- SQLite database connection
- CSV file export

## Future improvements

- Add a graphical user interface
- Add more subjects
- Add login functionality
- Display charts for student performance
