import streamlit as st

def show_header(title):
    st.markdown(f"""
    <div class="main-title">{title}</div>
    <hr>
    """, unsafe_allow_html=True)
