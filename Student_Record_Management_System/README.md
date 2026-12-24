# Student Record Management System

A beginner-friendly Python console project that manages student details using CSV or JSON files.

## Features

- Add a student record (Create)
- View all student records (Read)
- Search for a student by ID
- Update a student record (Update)
- Delete a student record (Delete)
- Sort students by marks
- Store data in CSV or JSON format
- Handle invalid input, duplicate IDs, missing records, and file errors

## Concepts used

- Functions and methods
- Parameters and return values
- Lambda functions
- List comprehensions
- File handling with `open()`
- CSV module
- JSON module
- Exception handling: `try`, `except`, `finally`
- Classes and objects

## Requirements

- Python 3.8 or later
- No external libraries required

## How to run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

   ```bash
   python main.py
   ```

4. Choose `csv` or `json` when prompted.
5. Use the menu to add, view, search, update, or delete student records.

The program creates `students.csv` or `students.json` in the same folder when records are saved.

## Example student details

- Student ID: S101
- Name: Anu
- Age: 19
- Course: CSE
- Marks: 88.5

## Project structure

```text
Student_Record_Management_System/
├── main.py
├── README.md
└── .gitignore
```

## Learning outcome

This project demonstrates how Python functions, file handling, CSV/JSON storage, and exception handling can be combined to build a simple real-world record management application.
