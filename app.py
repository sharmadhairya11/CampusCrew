
import streamlit as st

from students import register_student, students
from projects import create_project, projects
from matching import find_teammates
from requests import send_request, update_request, team_requests


st.set_page_config(
    page_title="Campus Crew",
    page_icon="🚀",
    layout="wide"
)

st.title("Campus Crew")
st.caption("Find your people. Build something together.")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "Register", "Explore Projects", "Find Teammates", "Team Requests"]
)


# HOME PAGE
if page == "Home":

    st.header("Welcome to Campus Crew!")

    col1, col2 = st.columns(2)

    col1.metric("Registered Students", len(students))
    col2.metric("Available Projects", len(projects))

    st.write("A place to discover projects and find teammates.")


# REGISTER PAGE
elif page == "Register":

    st.header("Student Registration")

    name = st.text_input("Your Name")
    usn = st.text_input("Your USN")
    email = st.text_input("BMSCE Email Address")

    st.caption("Format: name.branchyear@bmsce.ac.in")

    department = st.text_input("Department")
    year = st.selectbox("Year", ["1st", "2nd", "3rd", "4th"])

    skills = st.text_input("Skills (comma separated)")
    interests = st.text_input("Interests (comma separated)")

    if st.button("Register"):

        if name and usn and email and department and skills and interests:

            skill_list = [s.strip() for s in skills.split(",")]
            interest_list = [i.strip() for i in interests.split(",")]

            result = register_student(
                name,
                usn,
                email,
                department,
                year,
                skill_list,
                interest_list
            )

            if result == "Registration successful!":
                st.success(result)
            else:
                st.error(result)

        else:
            st.warning("Please fill all the fields.")


# EXPLORE PROJECTS PAGE
elif page == "Explore Projects":

    st.header("Explore Projects")

    st.subheader("Create a Project")

    project_id = st.text_input("Project ID")
    title = st.text_input("Project Title")
    description = st.text_area("Project Description")
    owner_name = st.text_input("Project Owner Name")
    owner_usn = st.text_input("Project Owner USN")
    required_skills = st.text_input("Required Skills (comma separated)")

    if st.button("Create Project"):

        if project_id and title and description and owner_name and owner_usn and required_skills:

            owner_found = False

            for student in students:

                if (
                    student["usn"].lower() == owner_usn.strip().lower()
                    and student["name"].lower() == owner_name.strip().lower()
                ):
                    owner_found = True
                    break

            if owner_found:

                skill_list = [
                    skill.strip()
                    for skill in required_skills.split(",")
                ]

                result = create_project(
                    project_id,
                    title,
                    description,
                    owner_name.strip(),
                    owner_usn.strip(),
                    skill_list
                )

                if result == "Project created successfully!":
                    st.success(result)
                else:
                    st.warning(result)

            else:
                st.error("Name and USN do not match any registered student.")

        else:
            st.warning("Please fill all the fields.")

    st.divider()

    st.subheader("Available Projects")

    if len(projects) == 0:
        st.info("No projects available yet.")

    else:

        for project in projects:

            st.markdown("---")
            st.subheader(project["title"])
            st.write(project["description"])
            st.write("Project ID:", project["project_id"])
            st.write("Owner:", project["owner_name"])
            st.write("Required Skills:", ", ".join(project["required_skills"]))


# FIND TEAMMATES PAGE
elif page == "Find Teammates":

    st.header("Find Teammates")

    if len(projects) == 0 or len(students) == 0:

        st.info("Register students and create projects first.")

    else:

        project_ids = [project["project_id"] for project in projects]

        selected_id = st.selectbox("Choose a project", project_ids)

        selected_project = None

        for project in projects:

            if project["project_id"] == selected_id:
                selected_project = project
                break

        st.write("Project:", selected_project["title"])
        st.write("Required Skills:", ", ".join(selected_project["required_skills"]))

        if st.button("Find Matches"):

            matches = find_teammates(students, selected_project)

            matches = [
                student for student in matches
                if student["usn"].lower() != selected_project["owner_usn"].lower()
            ]

            if len(matches) == 0:
                st.info("No matching teammates found.")

            else:

                for student in matches:

                    st.write("Name:", student["name"])
                    st.write("Match:", round(student["score"], 1), "%")
                    st.divider()


# TEAM REQUESTS PAGE
elif page == "Team Requests":

    st.header("Team Requests")

    st.subheader("Send a Request")

    student_usn = st.text_input("Enter Your USN", key="request_usn")

    if len(projects) == 0:

        st.info("No projects available.")

    else:

        project_ids = [project["project_id"] for project in projects]

        selected_id = st.selectbox("Select Project", project_ids)

        if st.button("Send Request"):

            student_found = False

            for student in students:

                if student["usn"].lower() == student_usn.strip().lower():
                    student_found = True
                    break

            selected_project = None

            for project in projects:

                if project["project_id"] == selected_id:
                    selected_project = project
                    break

            if not student_usn:
                st.warning("Enter your USN.")

            elif not student_found:
                st.error("Student not registered.")

            elif student_usn.strip().lower() == selected_project["owner_usn"].lower():
                st.warning("You cannot request to join your own project.")

            else:

                result = send_request(student_usn.strip(), selected_id)

                if result == "Request sent successfully!":
                    st.success(result)
                else:
                    st.warning(result)

    st.divider()

    # MANAGE INCOMING REQUESTS
    st.subheader("Manage Incoming Requests")

    owner_name = st.text_input("Enter Your Registered Name", key="owner_name")
    owner_usn = st.text_input("Enter Your USN", key="owner_usn")

    if st.button("View My Requests"):

        owner_verified = False

        for student in students:

            if (
                student["name"].lower() == owner_name.strip().lower()
                and student["usn"].lower() == owner_usn.strip().lower()
            ):
                owner_verified = True
                break

        owned_projects = []

        if owner_verified:

            for project in projects:

                if (
                    project["owner_name"].lower() == owner_name.strip().lower()
                    and project["owner_usn"].lower() == owner_usn.strip().lower()
                ):
                    owned_projects.append(project["project_id"])

        st.session_state["owned_projects"] = owned_projects
        st.session_state["owner_verified"] = owner_verified
        st.session_state["owner_checked"] = True

    if st.session_state.get("owner_checked", False):

        if not st.session_state.get("owner_verified", False):

            st.error("Name and USN do not match a registered student.")

        else:

            owned_projects = st.session_state.get("owned_projects", [])

            if len(owned_projects) == 0:

                st.info("You have not created any projects.")

            else:

                found_requests = False

                for request in team_requests:

                    if (
                        request["project_id"] in owned_projects
                        and request["status"] == "Pending"
                    ):

                        found_requests = True

                        project_name = ""

                        for project in projects:

                            if project["project_id"] == request["project_id"]:
                                project_name = project["title"]

                        student_name = "Unknown"

                        for student in students:

                            if student["usn"] == request["student_usn"]:
                                student_name = student["name"]

                        st.write("Project:", project_name)
                        st.write("Student:", student_name)
                        st.write("Status:", request["status"])

                        col1, col2 = st.columns(2)

                        with col1:

                            if st.button(
                                "Accept",
                                key="accept_" + request["student_usn"] + request["project_id"]
                            ):

                                result = update_request(
                                    request["student_usn"],
                                    request["project_id"],
                                    "Accepted"
                                )

                                st.success(result)
                                st.rerun()

                        with col2:

                            if st.button(
                                "Reject",
                                key="reject_" + request["student_usn"] + request["project_id"]
                            ):

                                result = update_request(
                                    request["student_usn"],
                                    request["project_id"],
                                    "Rejected"
                                )

                                st.success(result)
                                st.rerun()

                        st.divider()

                if not found_requests:
                    st.info("No pending requests.")
