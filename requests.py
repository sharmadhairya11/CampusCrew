team_requests = []

def send_request(student_usn, project_id):

    for request in team_requests:
        if (request["student_usn"] == student_usn
            and request["project_id"] == project_id):
            return "Request already exists!"

    request = {
        "student_usn": student_usn,
        "project_id": project_id,
        "status": "Pending"
    }

    team_requests.append(request)
    return "Request sent successfully!"


def display_requests():

    if len(team_requests) == 0:
        print("No requests available.")

    else:
        for request in team_requests:
            print(request)


def update_request(student_usn, project_id, new_status):

    for request in team_requests:

        if (request["student_usn"] == student_usn
            and request["project_id"] == project_id):

            if request["status"] != "Pending":
                return "Request already processed!"

            if new_status == "Accepted" or new_status == "Rejected":
                request["status"] = new_status
                return "Request updated successfully!"

            return "Invalid status!"

    return "Request not found!"


