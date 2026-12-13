
projects = []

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
            return "Project deleted successfully!"

    return "Project not found!"
