
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Campus Placement Analytics",
    page_icon="🎓",
    layout="wide"
)

# Load project files
BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "data" / "placement.csv")

with open(BASE_DIR / "model" / "placement_model.pkl", "rb") as file:
    model = pickle.load(file)

with open(BASE_DIR / "model" / "scaler.pkl", "rb") as file:
    scaler = pickle.load(file)

# Dashboard title
st.title("🎓 Campus Placement & Career Analytics")
st.write(
    "Analyze student placement trends and explore "
    "machine learning based placement classification."
)

st.caption(
    "Educational demonstration using 500 simulated student records. "
    "Predictions are not validated for real-world placement decisions."
)

# Dashboard metrics
total = len(df)
placed = int(df["placed"].sum())
not_placed = total - placed
placement_rate = (placed / total) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total)
col2.metric("Placed Students", placed)
col3.metric("Not Placed", not_placed)
col4.metric("Placement Rate", f"{placement_rate:.2f}%")

st.divider()

# Placement distribution
st.subheader("📊 Placement Distribution")

col1, col2 = st.columns(2)

with col1:
    st.write("Placement Status")
    status_data = pd.DataFrame({
        "Status": ["Placed", "Not Placed"],
        "Students": [placed, not_placed]
    }).set_index("Status")

    st.bar_chart(status_data)

with col2:
    st.write("Placement by Department")

    stream_data = (
        df.groupby("stream")["placed"]
        .mean()
        .mul(100)
        .round(2)
        .rename("Placement Percentage")
    )

    st.bar_chart(stream_data)

# Salary analysis
st.subheader("💰 Salary Analysis")

salary_data = df[df["placed"] == 1]

st.metric(
    "Average Salary",
    f"{salary_data['salary_lpa'].mean():.2f} LPA"
)

st.bar_chart(
    salary_data.groupby("stream")["salary_lpa"].mean()
)

# Student data explorer
st.subheader("🔍 Student Data Explorer")

selected_stream = st.selectbox(
    "Choose Department",
    ["All"] + sorted(df["stream"].unique().tolist())
)

if selected_stream == "All":
    filtered_data = df
else:
    filtered_data = df[df["stream"] == selected_stream]

st.dataframe(filtered_data, use_container_width=True)

# Machine Learning prediction
st.divider()
st.subheader("🤖 Student Placement Prediction")

st.write(
    "Enter a student's academic and skill details "
    "to explore the model's classification."
)

with st.form("prediction_form"):

    cgpa = st.slider("CGPA", 5.0, 10.0, 7.5, 0.1)

    internships = st.selectbox(
        "Number of Internships",
        [0, 1, 2, 3]
    )

    aptitude = st.slider(
        "Aptitude Score", 40, 100, 70
    )

    technical = st.slider(
        "Technical Score", 40, 100, 75
    )

    communication = st.slider(
        "Communication Score", 40, 100, 70
    )

    submitted = st.form_submit_button(
        "Predict Placement"
    )

if submitted:

    input_data = pd.DataFrame([{
        "internships": internships,
        "CGPA": cgpa,
        "aptitude_score": aptitude,
        "technical_score": technical,
        "communication_score": communication
    }])

    scaled_data = scaler.transform(input_data)

    prediction = model.predict(scaled_data)[0]

    score = model.predict_proba(scaled_data)[0][1] * 100

    if prediction == 1:
        st.success("Model classification: Placed")
    else:
        st.warning("Model classification: Not Placed")

    st.metric(
        "Model-estimated placement score",
        f"{score:.2f}%"
    )

    st.caption(
        "This score is the model's estimated class probability "
        "from synthetic training data, not a calibrated real-world "
        "chance of getting a job."
    )

# Footer
st.divider()

st.write(
    "Developed using Python, Pandas, SQL, "
    "Scikit-learn and Streamlit."
)
