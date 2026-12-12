
def calculate_match(student_skills, required_skills):

    matched_skills = []

    for skill in required_skills:
        if skill.lower() in [s.lower() for s in student_skills]:
            matched_skills.append(skill)

    if len(required_skills) == 0:
        return 0

    score = (len(matched_skills) / len(required_skills)) * 100

    return score


def find_teammates(students, project):

    matches = []

    for student in students:

        score = calculate_match(
            student["skills"],
            project["required_skills"]
        )

        if score > 0:
            matches.append({
                "name": student["name"],
                "usn": student["usn"],
                "score": score
            })

    matches.sort(
        key=lambda student: student["score"],
        reverse=True
    )

    return matches

