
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
                "email": row.get("email", ""),
                "department": row["department"],
                "year": row["year"],
                "skills": row["skills"].split(","),
                "interests": row["interests"].split(",")
            }

            students.append(student)

except FileNotFoundError:
    pass


def register_student(name, usn, email, department, year, skills, interests):

    email = email.strip().lower()
    usn = usn.strip()

    # Check email domain
    if not email.endswith("@bmsce.ac.in"):
        return "Please use your BMSCE email address!"

    # Check email structure
    email_parts = email.split("@")

    if len(email_parts) != 2:
        return "Invalid email format!"

    username = email_parts[0]
    username_parts = username.split(".")

    if len(username_parts) != 2:
        return "Use format: name.branchyear@bmsce.ac.in!"

    student_name = username_parts[0]
    branch_year = username_parts[1]

    if not student_name.isalpha():
        return "Invalid name in email!"

    if len(branch_year) < 3:
        return "Invalid branch and year format!"

    branch = branch_year[:-2]
    student_year = branch_year[-2:]

    if not branch.isalpha() or not student_year.isdigit():
        return "Use format: name.branchyear@bmsce.ac.in!"

    # Check duplicate USN and email
    for student in students:

        if student["usn"].lower() == usn.lower():
            return "USN already registered!"

        if student["email"].lower() == email:
            return "Email already registered!"

    # Create student
    student = {
        "name": name,
        "usn": usn,
        "email": email,
        "department": department,
        "year": year,
        "skills": skills,
        "interests": interests
    }

    students.append(student)

    # Save all students in CSV
    with open("students.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "name",
            "usn",
            "email",
            "department",
            "year",
            "skills",
            "interests"
        ])

        for student in students:

            writer.writerow([
                student["name"],
                student["usn"],
                student["email"],
                student["department"],
                student["year"],
                ",".join(student["skills"]),
                ",".join(student["interests"])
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
