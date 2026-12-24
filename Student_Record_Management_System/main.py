import csv
import json
from pathlib import Path


class StudentRecordError(Exception):
    """Base exception for student record errors."""


class DuplicateStudentError(StudentRecordError):
    """Raised when a student ID already exists."""


class StudentNotFoundError(StudentRecordError):
    """Raised when a student ID does not exist."""


class StudentRecordManager:
    def __init__(self, file_format="csv"):
        self.file_format = file_format.lower()
        if self.file_format not in ("csv", "json"):
            raise ValueError("File format must be csv or json.")

        self.file_path = Path(f"students.{self.file_format}")
        self.students = []
        self.load_records()

    def load_records(self):
        """Read student records from the selected CSV or JSON file."""
        try:
            if not self.file_path.exists():
                self.students = []
                return

            if self.file_format == "csv":
                with self.file_path.open("r", newline="", encoding="utf-8") as file:
                    self.students = list(csv.DictReader(file))
            else:
                with self.file_path.open("r", encoding="utf-8") as file:
                    self.students = json.load(file)

            if not isinstance(self.students, list):
                raise ValueError("The data file must contain a list of students.")

        except (json.JSONDecodeError, csv.Error, OSError, ValueError) as error:
            print(f"Could not load records: {error}")
            self.students = []

    def save_records(self):
        """Save all records to the selected file."""
        try:
            if self.file_format == "csv":
                fieldnames = ["student_id", "name", "age", "course", "marks"]
                with self.file_path.open("w", newline="", encoding="utf-8") as file:
                    writer = csv.DictWriter(file, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(self.students)
            else:
                with self.file_path.open("w", encoding="utf-8") as file:
                    json.dump(self.students, file, indent=4)
        except OSError as error:
            print(f"Could not save records: {error}")

    @staticmethod
    def get_student_id():
        student_id = input("Enter student ID: ").strip()
        if not student_id:
            raise ValueError("Student ID cannot be empty.")
        return student_id

    def add_student(self):
        try:
            student_id = self.get_student_id()

            # Lambda function: checks whether an ID is already present.
            id_exists = lambda student: student["student_id"] == student_id
            if any(map(id_exists, self.students)):
                raise DuplicateStudentError("A student with this ID already exists.")

            name = input("Enter student name: ").strip()
            age = int(input("Enter age: "))
            course = input("Enter course: ").strip()
            marks = float(input("Enter marks (0-100): "))

            if not name or not course:
                raise ValueError("Name and course cannot be empty.")
            if age <= 0:
                raise ValueError("Age must be greater than zero.")
            if not 0 <= marks <= 100:
                raise ValueError("Marks must be between 0 and 100.")

            student = {
                "student_id": student_id,
                "name": name,
                "age": str(age),
                "course": course,
                "marks": str(marks)
            }
            self.students.append(student)
            self.save_records()
            print("Student record added successfully.")

        except (ValueError, DuplicateStudentError) as error:
            print(f"Error: {error}")
        finally:
            print("Add operation completed.")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\n{:<12} {:<20} {:<8} {:<18} {:<8}".format(
            "ID", "NAME", "AGE", "COURSE", "MARKS"
        ))
        print("-" * 70)

        # List comprehension: creates a display list of student names.
        student_names = [student["name"] for student in self.students]
        for student in self.students:
            print("{:<12} {:<20} {:<8} {:<18} {:<8}".format(
                student["student_id"],
                student["name"],
                student["age"],
                student["course"],
                student["marks"]
            ))
        print(f"\nTotal students: {len(student_names)}")

    def find_student(self, student_id):
        for student in self.students:
            if student["student_id"] == student_id:
                return student
        raise StudentNotFoundError("Student ID was not found.")

    def search_student(self):
        try:
            student_id = self.get_student_id()
            student = self.find_student(student_id)
            print("\nStudent found:")
            for key, value in student.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
        except (ValueError, StudentNotFoundError) as error:
            print(f"Error: {error}")

    def update_student(self):
        try:
            student_id = self.get_student_id()
            student = self.find_student(student_id)

            print("Press Enter to keep the existing value.")
            name = input(f"Name [{student['name']}]: ").strip()
            age = input(f"Age [{student['age']}]: ").strip()
            course = input(f"Course [{student['course']}]: ").strip()
            marks = input(f"Marks [{student['marks']}]: ").strip()

            if name:
                student["name"] = name
            if age:
                if int(age) <= 0:
                    raise ValueError("Age must be greater than zero.")
                student["age"] = str(int(age))
            if course:
                student["course"] = course
            if marks:
                marks_value = float(marks)
                if not 0 <= marks_value <= 100:
                    raise ValueError("Marks must be between 0 and 100.")
                student["marks"] = str(marks_value)

            self.save_records()
            print("Student record updated successfully.")

        except (ValueError, StudentNotFoundError) as error:
            print(f"Error: {error}")
        finally:
            print("Update operation completed.")

    def delete_student(self):
        try:
            student_id = self.get_student_id()
            student = self.find_student(student_id)
            self.students.remove(student)
            self.save_records()
            print("Student record deleted successfully.")
        except (ValueError, StudentNotFoundError) as error:
            print(f"Error: {error}")

    def show_top_students(self):
        if not self.students:
            print("No student records found.")
            return

        # Lambda function: sorts students by marks in descending order.
        top_students = sorted(
            self.students,
            key=lambda student: float(student["marks"]),
            reverse=True
        )
        print("\nStudents sorted by marks:")
        for student in top_students:
            print(f"{student['name']} - {student['marks']} marks")


def main():
    print("=" * 48)
    print("       STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 48)

    while True:
        file_format = input("Choose storage format (csv/json): ").strip().lower()
        if file_format in ("csv", "json"):
            break
        print("Please enter either csv or json.")

    manager = StudentRecordManager(file_format)

    while True:
        print(f"\nStorage file: {manager.file_path}")
        print("\n1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort Students by Marks")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.search_student()
        elif choice == "4":
            manager.update_student()
        elif choice == "5":
            manager.delete_student()
        elif choice == "6":
            manager.show_top_students()
        elif choice == "7":
            print("Thank you for using the Student Record Management System!")
            break
        else:
            print("Invalid choice. Please select from 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
    finally:
        print("Program closed.")
