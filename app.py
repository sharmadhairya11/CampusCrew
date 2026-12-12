
import streamlit as st

st.set_page_config(
    page_title="Campus Crew",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CAMPUS CREW")
st.subheader("Find your people. Build something amazing!")

st.write("Your college collaboration platform.")

st.sidebar.title("Campus Crew")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Register", "Explore Projects",
     "Find Teammates", "Team Requests"]
)

if page == "Home":
    st.header("Welcome to Campus Crew!")
    st.write("What would you like to do today?")

elif page == "Register":
    st.header("📝 Student Registration")

    with st.form("registration_form"):

        name = st.text_input("Full Name")
        usn = st.text_input("USN")
        department = st.text_input("Department")
        year = st.selectbox(
            "Year",
            ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        )
        skills = st.text_input("Your Skills (comma separated)")
        interests = st.text_input("Your Interests")

        submitted = st.form_submit_button("Register")

        if submitted:
            st.success("Registration form submitted!")

elif page == "Explore Projects":
    st.header("📁 Explore Projects")
    st.info("Project listings will appear here.")

elif page == "Find Teammates":
    st.header("👥 Find Teammates")
    st.info("Matching students will appear here.")

elif page == "Team Requests":
    st.header("📩 Team Requests")
    st.info("Your team requests will appear here.")
