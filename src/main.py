"""
Student Record and Academic Management System - Version 3
Beginner-friendly console application using modular functions and JSON file storage.
"""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.json"


def load_data(file_path=DATA_FILE):
    """Load student records; return an empty list when the file does not exist."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)
            if not isinstance(records, list):
                raise ValueError("Student data must be a list.")
            return records
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f"Data file contains invalid JSON: {error}") from error


def save_data(students, file_path=DATA_FILE):
    """Save all student records permanently as formatted JSON."""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


def calculate_average(marks):
    """Return average marks, or zero when no marks are supplied."""
    return sum(marks) / len(marks) if marks else 0.0


def calculate_grade(average):
    """Assign a grade using the project's stated grading scale."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def find_student(students, roll_no):
    """Return a matching student dictionary, or None."""
    for student in students:
        if student["roll_no"].casefold() == roll_no.casefold():
            return student
    return None


def add_student(students, roll_no, name, age, marks, attendance):
    """Validate and append a new student record."""
    roll_no, name = roll_no.strip(), name.strip()
    if not roll_no or not name:
        raise ValueError("Roll number and name cannot be empty.")
    if find_student(students, roll_no):
        raise ValueError("A student with this roll number already exists.")
    if not isinstance(age, int) or not 1 <= age <= 120:
        raise ValueError("Age must be an integer between 1 and 120.")
    if not marks or any(not isinstance(m, (int, float)) or not 0 <= m <= 100 for m in marks):
        raise ValueError("Enter at least one mark, each between 0 and 100.")
    if not isinstance(attendance, (int, float)) or not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100.")
    student = {
        "roll_no": roll_no, "name": name, "age": age,
        "marks": [float(m) for m in marks],
        "attendance": float(attendance)
    }
    students.append(student)
    return student


def update_student(students, roll_no, name=None, age=None, marks=None, attendance=None):
    """Update supplied fields of an existing student."""
    student = find_student(students, roll_no)
    if student is None:
        raise ValueError("Student record not found.")
    if name is not None:
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        student["name"] = name.strip()
    if age is not None:
        if not isinstance(age, int) or not 1 <= age <= 120:
            raise ValueError("Age must be between 1 and 120.")
        student["age"] = age
    if marks is not None:
        if not marks or any(not isinstance(m, (int, float)) or not 0 <= m <= 100 for m in marks):
            raise ValueError("Marks must be between 0 and 100.")
        student["marks"] = [float(m) for m in marks]
    if attendance is not None:
        if not isinstance(attendance, (int, float)) or not 0 <= attendance <= 100:
            raise ValueError("Attendance must be between 0 and 100.")
        student["attendance"] = float(attendance)
    return student


def delete_student(students, roll_no):
    """Delete a student by roll number. Return the deleted record."""
    student = find_student(students, roll_no)
    if student is None:
        raise ValueError("Student record not found.")
    students.remove(student)
    return student


def generate_report(student):
    """Build a readable report card for one student."""
    average = calculate_average(student["marks"])
    return {
        "roll_no": student["roll_no"],
        "name": student["name"],
        "age": student["age"],
        "marks": student["marks"],
        "average": round(average, 2),
        "grade": calculate_grade(average),
        "attendance": round(student["attendance"], 2)
    }


def generate_reports(students):
    """Return report cards sorted by roll number."""
    return [generate_report(s) for s in sorted(students, key=lambda x: x["roll_no"].casefold())]


def display_student(student):
    report = generate_report(student)
    print(f"\nRoll No.: {report['roll_no']}\nName: {report['name']}\nAge: {report['age']}")
    print(f"Marks: {', '.join(str(m) for m in report['marks'])}")
    print(f"Average: {report['average']:.2f}\nGrade: {report['grade']}")
    print(f"Attendance: {report['attendance']:.2f}%")


def read_marks():
    raw = input("Enter marks separated by commas (0-100): ")
    try:
        return [float(item.strip()) for item in raw.split(",")]
    except ValueError as error:
        raise ValueError("Marks must be numeric values separated by commas.") from error


def read_number(prompt, integer=False):
    try:
        value = float(input(prompt))
        if integer:
            if not value.is_integer():
                raise ValueError
            return int(value)
        return value
    except ValueError as error:
        raise ValueError("Please enter a valid number.") from error


def menu():
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM V3 =====")
    print("1. Add student")
    print("2. Search student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Calculate average and grade")
    print("6. Generate all report cards")
    print("7. Save records")
    print("8. Load records")
    print("9. List all students")
    print("0. Exit")


def run_app():
    try:
        students = load_data()
    except ValueError as error:
        print(f"Could not load data: {error}")
        students = []
    while True:
        menu()
        choice = input("Enter choice: ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: ")
                name = input("Student name: ")
                age = read_number("Age: ", integer=True)
                marks = read_marks()
                attendance = read_number("Attendance percentage: ")
                add_student(students, roll, name, age, marks, attendance)
                save_data(students)
                print("Student added and saved successfully.")
            elif choice == "2":
                student = find_student(students, input("Enter roll number: ").strip())
                if student:
                    display_student(student)
                else:
                    print("Student record not found.")
            elif choice == "3":
                roll = input("Roll number to update: ").strip()
                student = find_student(students, roll)
                if not student:
                    raise ValueError("Student record not found.")
                print("Press Enter to keep an existing value.")
                name = input(f"Name [{student['name']}]: ").strip()
                age_text = input(f"Age [{student['age']}]: ").strip()
                marks_text = input("New marks (comma-separated, blank to keep): ").strip()
                attendance_text = input(f"Attendance [{student['attendance']}]: ").strip()
                update_student(
                    students, roll,
                    name=name if name else None,
                    age=int(age_text) if age_text else None,
                    marks=[float(x.strip()) for x in marks_text.split(",")] if marks_text else None,
                    attendance=float(attendance_text) if attendance_text else None
                )
                save_data(students)
                print("Student updated successfully.")
            elif choice == "4":
                roll = input("Roll number to delete: ").strip()
                deleted = delete_student(students, roll)
                save_data(students)
                print(f"Deleted record for {deleted['name']}.")
            elif choice == "5":
                student = find_student(students, input("Enter roll number: ").strip())
                if not student:
                    raise ValueError("Student record not found.")
                report = generate_report(student)
                print(f"Average: {report['average']:.2f} | Grade: {report['grade']}")
            elif choice == "6":
                reports = generate_reports(students)
                if not reports:
                    print("No student records available.")
                for report in reports:
                    print(f"{report['roll_no']} | {report['name']} | Avg: {report['average']:.2f} | "
                          f"Grade: {report['grade']} | Attendance: {report['attendance']:.2f}%")
            elif choice == "7":
                save_data(students)
                print("Records saved.")
            elif choice == "8":
                students = load_data()
                print(f"Loaded {len(students)} student record(s).")
            elif choice == "9":
                if not students:
                    print("No student records available.")
                for student in sorted(students, key=lambda x: x["roll_no"].casefold()):
                    print(f"{student['roll_no']} - {student['name']}")
            elif choice == "0":
                save_data(students)
                print("Records saved. Goodbye!")
                break
            else:
                print("Invalid menu choice. Select a listed option.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run_app()
