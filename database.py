import json
from pathlib import Path
from student import Student

FILE = Path(__file__).parent / "data" / "students.json"


def load_students():

    if not FILE.exists():
        return {}

    with FILE.open("r", encoding="utf-8") as file:
        records = json.load(file)

    students = {}

    for row in records:
        student = Student(
            row["sid"],
            row["name"],
            row["age"],
            row["dept"]
        )

        if student.sid in students:
            raise ValueError("Duplicate ID in file")

        students[student.sid] = student

    return students


def save_students(students):

    FILE.parent.mkdir(exist_ok=True)

    records = [s.to_record() for s in students.values()]

    with FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)