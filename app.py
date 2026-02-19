import streamlit as st

# Import pages
import pages.ai_assistant as ai_assistant
import pages.mood_tracker as mood_tracker
import pages.reports as reports

# Page config
st.set_page_config(page_title="Mental Health AI", layout="wide")

st.title("🧠 Mental Health AI Project")

# Sidebar Navigation
st.sidebar.title("Navigation")
selected = st.sidebar.radio(
    "Go to",
    ["AI Assistant", "Mood Tracker", "Reports"]
)

# Page Routing
if selected == "AI Assistant":
    ai_assistant.show_page()

elif selected == "Mood Tracker":
    mood_tracker.show_page()

elif selected == "Reports":
    reports.show_page()
