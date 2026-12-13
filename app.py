
import streamlit as st
from students import register_student, students
from projects import create_project, projects
from matching import find_teammates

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

# Home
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


# Register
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


# Explore Projects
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


# Find Teammates
elif page == "Find Teammates":

    st.title("Find Your Teammates")
    st.write("Discover students with matching skills.")

    st.divider()

    if len(projects) == 0:
        st.info("Create a project first to find teammates.")

    elif len(students) == 0:
        st.info("No students have registered yet.")

    else:
        st.subheader("Select a Project")

        project_ids = []

        for project in projects:
            project_ids.append(project["project_id"])

        selected_id = st.selectbox(
            "Choose Project",
            project_ids
        )

        selected_project = None

        for project in projects:
            if project["project_id"] == selected_id:
                selected_project = project

        if st.button("Find Matches"):

            matches = find_teammates(
                students,
                selected_project
            )

            st.subheader("Matching Students")

            if len(matches) == 0:
                st.warning("No matching students found.")

            else:
                for student in matches:

                    st.write("###", student["name"])
                    st.write("USN:", student["usn"])
                    st.write(
                        "Skill Match:",
                        round(student["score"], 2), "%"
                    )

                    st.divider()


# Team Requests
elif page == "Team Requests":

    st.title("Team Requests")
    st.write("Manage your collaboration requests.")
