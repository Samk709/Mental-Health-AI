import streamlit as st

st.title("🤖 AI Mental Health Assistant")

user_input = st.text_area("How are you feeling today?")

if st.button("Get Support"):
    if "sad" in user_input.lower():
        st.success("I'm here for you ❤️ Remember tough times don’t last.")
    elif "happy" in user_input.lower():
        st.success("That’s amazing! Keep spreading positivity 😊")
    else:
        st.info("Thank you for sharing. You're not alone.")
