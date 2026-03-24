import streamlit as st
import pandas as pd
import datetime
import os

# Create data folder
os.makedirs("data", exist_ok=True)
PROGRESS_FILE = "data/progress.csv"

# -------------------------------
# PAGE CONFIG

st.set_page_config(page_title="Smart Study Planner", layout="wide")

st.title("📚 Smart Study Planner")

# -------------------------------
# INPUT SECTION

st.subheader("📝 Enter Study Details")
subject_options = [
    "Math", "Science", "English", "Physics",
    "Chemistry", "Biology", "History",
    "Geography", "Computer", "Economics"
]

selected_subjects = st.multiselect("Select Subjects", subject_options)

# Add custom subject
custom_subject = st.text_input("Add custom subject")

if custom_subject:
    selected_subjects.append(custom_subject)

hours = st.slider("Study hours per day", 1, 24)

# -------------------------------
# GENERATE PLAN

def generate_plan(subjects, hours):
    if len(subjects) == 0:
        return []

    per_subject = hours / len(subjects)

    plan = []
    start = 8  # Start time (9 AM)

    for sub in subjects:
        end = start + per_subject
        plan.append((sub, round(start, 2), round(end, 2)))
        start = end

    return plan

# -------------------------------
# DISPLAY PLAN

if st.button("🚀 Generate Plan"):
    plan = generate_plan(selected_subjects, hours)

    if not plan:
        st.warning("Please enter valid subjects")
    else:
        st.success("✅ Study Plan Generated")

        for sub, start, end in plan:
            st.write(f"📘 {sub}: {start} → {end}")

# -------------------------------
# PROGRESS TRACKING

st.subheader("📊 Track Progress")


if selected_subjects:
    selected = st.selectbox("Select Subject", selected_subjects)

    if st.button("✅ Mark as Done"):
        df = pd.DataFrame([[selected, "Done", datetime.datetime.now()]],
                          columns=["Subject", "Status", "Time"])

        if os.path.exists(PROGRESS_FILE):
            df.to_csv(PROGRESS_FILE, mode="a", header=False, index=False)
        else:
            df.to_csv(PROGRESS_FILE, index=False)

        st.success("Progress Saved!")

# -------------------------------
# SHOW PROGRESS

if os.path.exists(PROGRESS_FILE):
    st.subheader("📈 Progress History")
    progress_df = pd.read_csv(PROGRESS_FILE)
    st.dataframe(progress_df)

# -------------------------------
# REMINDER SECTION

st.subheader("⏰ Reminder")

current_hour = datetime.datetime.now().hour
st.info(f"Current Time: {current_hour}:00")

if 9 <= current_hour <= 18:
    st.warning("📢 It's study time! Stay focused 💪")
else:
    st.success("😴 Rest time. Recharge yourself!")

# -------------------------------
# SIMPLE AI STUDY TIPS

st.subheader("🤖 Study Tips")

if st.button("Get Tips"):
    tips = [
        "Take short breaks every 25 minutes (Pomodoro Technique)",
        "Revise daily for better retention",
        "Avoid distractions while studying",
        "Practice active recall",
        "Stay hydrated and take proper sleep"
    ]

    for tip in tips:
        st.write("👉", tip)



# streamlit run app.py