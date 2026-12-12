import sqlite3
import csv
from pathlib import Path

DB_FILE = Path(__file__).with_name("students.db")


def connect():
    return sqlite3.connect(DB_FILE)


def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                python_marks INTEGER NOT NULL,
                sql_marks INTEGER NOT NULL,
                attendance REAL NOT NULL
            )
        """)


def get_mark(prompt):
    while True:
        try:
            value = int(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Enter a mark between 0 and 100.")
        except ValueError:
            print("Please enter a whole number.")


def get_attendance():
    while True:
        try:
            value = float(input("Attendance percentage (0-100): "))
            if 0 <= value <= 100:
                return value
            print("Enter a value between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student():
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    python_marks = get_mark("Python marks (0-100): ")
    sql_marks = get_mark("SQL marks (0-100): ")
    attendance = get_attendance()

    with connect() as conn:
        conn.execute(
            "INSERT INTO students (name, python_marks, sql_marks, attendance) VALUES (?, ?, ?, ?)",
            (name, python_marks, sql_marks, attendance)
        )
    print("Student record added successfully.")


def list_students():
    with connect() as conn:
        rows = conn.execute(
            "SELECT id, name, python_marks, sql_marks, attendance FROM students ORDER BY id"
        ).fetchall()

    if not rows:
        print("No student records found.")
        return

    print("\nID | Name | Python | SQL | Attendance")
    print("-" * 48)
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]:.1f}%")


def search_student():
    keyword = input("Enter student name to search: ").strip()
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, name, python_marks, sql_marks, attendance
               FROM students WHERE name LIKE ? ORDER BY name""",
            (f"%{keyword}%",)
        ).fetchall()

    if not rows:
        print("No matching student found.")
        return

    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Python: {row[2]} | SQL: {row[3]} | Attendance: {row[4]:.1f}%")


def update_student():
    try:
        student_id = int(input("Enter student ID to update: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    with connect() as conn:
        existing = conn.execute(
            "SELECT id FROM students WHERE id = ?", (student_id,)
        ).fetchone()

    if not existing:
        print("Student ID not found.")
        return

    name = input("New student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    python_marks = get_mark("New Python marks (0-100): ")
    sql_marks = get_mark("New SQL marks (0-100): ")
    attendance = get_attendance()

    with connect() as conn:
        conn.execute(
            """UPDATE students
               SET name = ?, python_marks = ?, sql_marks = ?, attendance = ?
               WHERE id = ?""",
            (name, python_marks, sql_marks, attendance, student_id)
        )
    print("Student record updated.")


def delete_student():
    try:
        student_id = int(input("Enter student ID to delete: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    with connect() as conn:
        cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    print("Student record deleted." if cursor.rowcount else "Student ID not found.")


def show_report():
    with connect() as conn:
        rows = conn.execute(
            """SELECT name, python_marks, sql_marks, attendance
               FROM students"""
        ).fetchall()

    if not rows:
        print("Add student records to view the report.")
        return

    averages = [(row[0], (row[1] + row[2]) / 2) for row in rows]
    class_average = sum(item[1] for item in averages) / len(averages)
    top_student = max(averages, key=lambda item: item[1])
    avg_attendance = sum(row[3] for row in rows) / len(rows)

    print("\nSTUDENT PERFORMANCE REPORT")
    print("-" * 30)
    print(f"Total students: {len(rows)}")
    print(f"Class average: {class_average:.2f}/100")
    print(f"Average attendance: {avg_attendance:.1f}%")
    print(f"Top performer: {top_student[0]} ({top_student[1]:.2f}/100)")


def export_csv():
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, name, python_marks, sql_marks, attendance
               FROM students ORDER BY id"""
        ).fetchall()

    if not rows:
        print("No records available to export.")
        return

    output = Path(__file__).with_name("student_report.csv")
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Python Marks", "SQL Marks", "Attendance"])
        writer.writerows(rows)

    print(f"CSV exported to: {output.name}")


def main():
    create_table()
    actions = {
        "1": add_student,
        "2": list_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": show_report,
        "7": export_csv,
    }

    while True:
        print("\n===== STUDENT PERFORMANCE ANALYZER =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. View performance report")
        print("7. Export report to CSV")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Thank you for using Student Performance Analyzer.")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Please choose again.")


if __name__ == "__main__":
    main()
