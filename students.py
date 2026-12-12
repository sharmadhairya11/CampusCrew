
students = []

def register_student(name, usn, department, year, skills, interests):

    student = {
        "name": name,
        "usn": usn,
        "department": department,
        "year": year,
        "skills": skills,
        "interests": interests
    }

    for existing_student in students:
        if existing_student["usn"] == usn:
            return "Student already registered!"

    students.append(student)

    return "Registration successful!"


def display_students():

    if len(students) == 0:
        print("No students registered yet.")

    else:
        for student in students:
            print(student)


def search_student(usn):

    for student in students:
        if student["usn"] == usn:
            return student

    return "Student not found!"


# Testing student registration

print(register_student(
    "Ananya",
    "1WA26CS101",
    "CSE",
    "2nd Year",
    ["Python", "HTML"],
    ["Web Development", "AI"]
))

print(register_student(
    "Rahul",
    "1WA26CS102",
    "CSE",
    "2nd Year",
    ["Java", "Python"],
    ["App Development"]
))

# Display all students
print("\n--- REGISTERED STUDENTS ---")
display_students()

# Search student
print("\n--- SEARCH RESULT ---")
print(search_student("1WA26CS101"))

# Test duplicate registration
print("\n--- DUPLICATE CHECK ---")
print(register_student(
    "Ananya",
    "1WA26CS101",
    "CSE",
    "2nd Year",
    ["Python"],
    ["AI"]
))

