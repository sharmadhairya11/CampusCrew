
import streamlit as st
from students import register_student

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

# Find Teammates
elif page == "Find Teammates":

    st.title("Find Your Teammates")
    st.write("Discover students with matching skills.")

# Team Requests
elif page == "Team Requests":

    st.title("Team Requests")
    st.write("Manage your collaboration requests.")
