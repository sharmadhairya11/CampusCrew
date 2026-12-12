
import streamlit as st

st.set_page_config(
    page_title="Campus Crew",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Campus Crew")
st.subheader("Find your people. Build something amazing!")

st.write(
    "A platform for college students to find teammates "
    "for projects, hackathons and competitions."
)

st.divider()

st.header("Welcome to Campus Crew!")

st.write("What would you like to do today?")

col1, col2 = st.columns(2)

with col1:
    st.subheader("👥 Find Teammates")
    st.write("Discover students with matching skills.")

    st.subheader("📁 Explore Projects")
    st.write("Find exciting projects to join.")

with col2:
    st.subheader("📝 Register")
    st.write("Create your student profile.")

    st.subheader("📩 Team Requests")
    st.write("Manage your team requests.")

