
import csv

students = []

# Load previously registered students
try:
    with open("students.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = {
                "name": row["name"],
                "usn": row["usn"],
                "department": row["department"],
                "year": row["year"],
                "skills": row["skills"].split(","),
                "interests": row["interests"].split(",")
            }

            students.append(student)

except FileNotFoundError:
    pass


def register_student(name, usn, department, year, skills, interests):

    for student in students:
        if student["usn"] == usn:
            return "Student already registered!"

    student = {
        "name": name,
        "usn": usn,
        "department": department,
        "year": year,
        "skills": skills,
        "interests": interests
    }

    students.append(student)

    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if len(students) == 1:
            writer.writerow([
                "name", "usn", "department",
                "year", "skills", "interests"
            ])

        writer.writerow([
            name,
            usn,
            department,
            year,
            ",".join(skills),
            ",".join(interests)
        ])

    return "Registration successful!"


def display_students():

    for student in students:
        print(student)


def search_student(usn):

    for student in students:
        if student["usn"] == usn:
            return student

    return "Student not found!"
