
import streamlit as st

from students import register_student, students
from projects import create_project, projects
from matching import find_teammates
from requests import send_request, update_request, team_requests

st.set_page_config(
    page_title="Campus Crew",
    page_icon="✦",
    layout="wide"
)

# Sidebar
st.sidebar.title("✦ CAMPUS CREW")
st.sidebar.caption("FIND. COLLABORATE. CREATE.")

page = st.sidebar.radio(
    "MENU",
    ["Home", "Register", "Explore Projects",
     "Find Teammates", "Team Requests"]
)


# HOME
if page == "Home":

    st.title("Find your people.")
    st.header("Build something amazing.")
    st.write("Your college collaboration platform.")

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Find Teammates")
        st.write("Connect with students.")

    with col2:
        st.subheader("Explore Projects")
        st.write("Discover exciting ideas.")

    with col3:
        st.subheader("Build Together")
        st.write("Turn ideas into reality.")

    st.divider()

    st.subheader("Campus Crew Statistics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Registered Students", len(students))

    with col2:
        st.metric("Available Projects", len(projects))


# REGISTER
elif page == "Register":

    st.title("Create Your Profile")
    st.write("Join the Campus Crew community.")

    name = st.text_input("Full Name")
    usn = st.text_input("USN")
    department = st.text_input("Department")

    year = st.selectbox(
        "Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    skills = st.text_input("Skills (separate with commas)")
    interests = st.text_input("Interests (separate with commas)")

    if st.button("Join Campus Crew"):

        if name and usn and department and skills and interests:

            skill_list = [s.strip() for s in skills.split(",")]
            interest_list = [i.strip() for i in interests.split(",")]

            result = register_student(
                name,
                usn,
                department,
                year,
                skill_list,
                interest_list
            )

            if result == "Registration successful!":
                st.success(result)
            else:
                st.warning(result)

        else:
            st.warning("Please fill all the fields.")


# EXPLORE PROJECTS
elif page == "Explore Projects":

    st.title("Explore Projects")
    st.write("Find something exciting to work on.")

    st.divider()

    st.subheader("Available Projects")

    if len(projects) == 0:
        st.info("No projects available yet.")

    else:
        for project in projects:

            st.subheader(project["title"])
            st.write(project["description"])
            st.write("Project Owner:", project["owner"])
            st.write(
                "Required Skills:",
                ", ".join(project["required_skills"])
            )

            st.divider()

    st.subheader("Create a New Project")

    project_id = st.text_input("Project ID")
    title = st.text_input("Project Title")
    description = st.text_area("Project Description")
    owner = st.text_input("Your USN")
    required_skills = st.text_input(
        "Required Skills (comma separated)"
    )

    if st.button("Create Project"):

        if project_id and title and description and owner and required_skills:

            skill_list = [
                s.strip() for s in required_skills.split(",")
            ]

            owner_found = False

            for student in students:
                if student["usn"] == owner:
                    owner_found = True

            if not owner_found:
                st.warning("Please register before creating a project.")

            else:
                result = create_project(
                    project_id,
                    title,
                    description,
                    owner,
                    skill_list
                )

                if result == "Project created successfully!":
                    st.success(result)
                else:
                    st.warning(result)

        else:
            st.warning("Please fill all the fields.")


# FIND TEAMMATES
elif page == "Find Teammates":

    st.title("Find Your Teammates")
    st.write("Discover students with matching skills.")

    st.divider()

    if len(projects) == 0:
        st.info("Create a project first to find teammates.")

    elif len(students) == 0:
        st.info("No students have registered yet.")

    else:
        project_ids = []

        for project in projects:
            project_ids.append(project["project_id"])

        selected_id = st.selectbox(
            "Choose a Project",
            project_ids
        )

        selected_project = None

        for project in projects:
            if project["project_id"] == selected_id:
                selected_project = project

        st.write("Project:", selected_project["title"])
        st.write(
            "Required Skills:",
            ", ".join(selected_project["required_skills"])
        )

        if st.button("Find Matches"):

            matches = find_teammates(
                students,
                selected_project
            )

            found = False

            st.subheader("Matching Students")

            for student in matches:

                if student["usn"] != selected_project["owner"]:

                    found = True

                    st.markdown("### " + student["name"])
                    st.write("USN:", student["usn"])
                    st.write(
                        "Skill Match:",
                        round(student["score"], 2), "%"
                    )

                    st.divider()

            if not found:
                st.warning("No matching students found.")


# TEAM REQUESTS
elif page == "Team Requests":

    st.title("Team Requests")
    st.write("Send requests or manage requests for your projects.")

    st.divider()

    # SEND REQUEST
    st.subheader("Send a Team Request")

    if len(projects) == 0:
        st.info("No projects available.")

    elif len(students) == 0:
        st.info("Register as a student first.")

    else:

        student_usn = st.text_input(
            "Your USN",
            key="request_student_usn"
        )

        project_ids = []

        for project in projects:
            project_ids.append(project["project_id"])

        selected_id = st.selectbox(
            "Choose a Project",
            project_ids,
            key="request_project"
        )

        if st.button("Send Request"):

            student_found = False

            for student in students:
                if student["usn"] == student_usn:
                    student_found = True

            selected_project = None

            for project in projects:
                if project["project_id"] == selected_id:
                    selected_project = project

            if not student_found:
                st.warning("Please enter a registered USN.")

            elif student_usn == selected_project["owner"]:
                st.warning("You cannot request to join your own project.")

            else:
                result = send_request(student_usn, selected_id)

                if result == "Request sent successfully!":
                    st.success(result)
                else:
                    st.warning(result)

    st.divider()

    # PROJECT OWNER SECTION
    st.subheader("Manage Incoming Requests")

    owner_usn = st.text_input(
        "Enter your registered USN",
        key="owner_usn"
    )

    if st.button("View My Requests"):

        owner_found = False

        for student in students:
            if student["usn"] == owner_usn:
                owner_found = True

        if not owner_found:
            st.warning("Student not found.")
            st.session_state["owned_projects"] = []

        else:
            owned_projects = []

            for project in projects:
                if project["owner"] == owner_usn:
                    owned_projects.append(project)

            st.session_state["owned_projects"] = owned_projects

            if len(owned_projects) == 0:
                st.info("You have not created any projects.")

    if "owned_projects" in st.session_state:

        for project in st.session_state["owned_projects"]:

            st.subheader(project["title"])

            found_request = False

            for request in team_requests:

                if (
                    request["project_id"] == project["project_id"]
                    and request["status"] == "Pending"
                ):

                    found_request = True

                    st.write("Student USN:", request["student_usn"])
                    st.write("Status: Pending")

                    col1, col2 = st.columns(2)

                    with col1:

                        if st.button(
                            "Accept",
                            key="accept_" + request["student_usn"] + "_" + str(project["project_id"])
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
                            key="reject_" + request["student_usn"] + "_" + str(project["project_id"])
                        ):

                            result = update_request(
                                request["student_usn"],
                                request["project_id"],
                                "Rejected"
                            )

                            st.warning(result)
                            st.rerun()

            if not found_request:
                st.info("No pending requests for this project.")

            st.divider()
