import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Mental Health Dashboard")

# Sample Data
data = {
    "Mood": ["Happy", "Sad", "Neutral", "Anxious"],
    "Count": [40, 15, 25, 20]
}

df = pd.DataFrame(data)

st.subheader("Mood Distribution")
st.dataframe(df)

# Plot
fig, ax = plt.subplots()
ax.bar(df["Mood"], df["Count"])
st.pyplot(fig)
