
import csv

projects = []

# Load saved projects when the app starts
try:
    file = open("projects.csv", "r", newline="")
    reader = csv.DictReader(file)

    for row in reader:
        row["required_skills"] = row["required_skills"].split(",")
        projects.append(row)

    file.close()

except FileNotFoundError:
    pass


def save_projects():
    file = open("projects.csv", "w", newline="")
    fields = ["project_id", "title", "description", "owner_name", "owner_usn", "required_skills"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for project in projects:
        saved_project = project.copy()
        saved_project["required_skills"] = ",".join(project["required_skills"])
        writer.writerow(saved_project)

    file.close()


def create_project(project_id, title, description, owner_name, owner_usn, required_skills):
    for project in projects:
        if project["project_id"] == project_id:
            return "Project ID already exists!"

    project = {
        "project_id": project_id,
        "title": title,
        "description": description,
        "owner_name": owner_name,
        "owner_usn": owner_usn,
        "required_skills": required_skills
    }

    projects.append(project)
    save_projects()

    return "Project created successfully!"


def display_projects():
    if len(projects) == 0:
        print("No projects available.")
    else:
        for project in projects:
            print(project)


def search_project(project_id):
    for project in projects:
        if project["project_id"] == project_id:
            return project
    return "Project not found!"


def delete_project(project_id):
    for project in projects:
        if project["project_id"] == project_id:
            projects.remove(project)
            save_projects()
            return "Project deleted successfully!"

    return "Project not found!"
