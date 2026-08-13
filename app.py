import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("🎓 Student Performance Predictor")
st.write("Enter your details to predict your final marks.")

hours = st.number_input("Study Hours", min_value=0.0, max_value=24.0, value=5.0)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0,
    max_value=100,
    value=75
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0,
    max_value=100,
    value=70
)

assignments = st.number_input(
    "Assignments Completed",
    min_value=0,
    max_value=10,
    value=5
)

sleep_hours = st.number_input(
    "Sleep Hours",
    min_value=1.0,
    max_value=16.0,
    value=7.0
)

if st.button("🎯 Predict Final Marks"):

    new_student = pd.DataFrame([[
        hours,
        attendance,
        previous_marks,
        assignments,
        sleep_hours
    ]], columns=[
        "Hours",
        "Attendance",
        "PreviousMarks",
        "Assignments",
        "SleepHours"
    ])

    prediction = model.predict(new_student)

    prediction = max(0, min(100, prediction[0]))

    st.success(f"🎓 Predicted Final Marks: {prediction:.1f}")
    if prediction >= 90:
        st.info("🌟 Excellent performance!")
    elif prediction >= 75:
        st.info("👍 Good performance! Keep it up!")
    elif prediction >= 50:
        st.info("📚 You're on track, but there is room for improvement.")
    else:
        st.warning("⚠️ Consider improving your study habits and preparation.")
    