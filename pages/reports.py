import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def show_page():
    st.title("📊 Mental Health Reports")

    # Dummy mood data (you can connect real data later)
    data = {
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Mood Score": [5, 6, 4, 7, 8, 6, 9]
    }

    df = pd.DataFrame(data)

    st.subheader("📅 Weekly Mood Chart")

    fig, ax = plt.subplots()
    ax.plot(df["Day"], df["Mood Score"], marker='o')
    ax.set_xlabel("Day")
    ax.set_ylabel("Mood Score")
    ax.set_title("Weekly Mood Trend")

    st.pyplot(fig)

    st.subheader("📋 Mood Data Table")
    st.dataframe(df)
