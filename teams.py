
teams = []

def create_team(project_id, team_name, leader_usn):

    for team in teams:
        if team["project_id"] == project_id:
            return "Team already exists for this project!"

    new_team = {
        "project_id": project_id,
        "team_name": team_name,
        "leader": leader_usn,
        "members": [leader_usn]
    }

    teams.append(new_team)

    return "Team created successfully!"


def add_member(project_id, student_usn):

    for team in teams:

        if team["project_id"] == project_id:

            if student_usn in team["members"]:
                return "Student already in team!"

            team["members"].append(student_usn)

            return "Member added successfully!"

    return "Team not found!"


def display_team(project_id):

    for team in teams:

        if team["project_id"] == project_id:
            print("Team Name:", team["team_name"])
            print("Leader:", team["leader"])
            print("Members:", team["members"])
            return

    print("Team not found!")


def remove_member(project_id, student_usn):

    for team in teams:

        if team["project_id"] == project_id:

            if student_usn == team["leader"]:
                return "Team leader cannot be removed!"

            if student_usn in team["members"]:
                team["members"].remove(student_usn)
                return "Member removed successfully!"

            return "Student is not in this team!"

    return "Team not found!"

