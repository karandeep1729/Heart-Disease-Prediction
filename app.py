import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("model.pkl")

st.title(" Heart Disease Prediction App")
st.write("Enter patient details:")

# Inputs
age = st.number_input("Age", min_value=1, max_value=120, value=25)

sex = st.selectbox("Sex", ["Female", "Male"])
sex = 0 if sex == "Female" else 1

cp_dict = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}
cp = st.selectbox("Chest Pain Type", list(cp_dict.keys()))
cp = cp_dict[cp]

trestbps = st.number_input("Resting Blood Pressure (mm Hg)", value=120)
chol = st.number_input("Cholesterol (mg/dl)", value=200)

fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["No", "Yes"])
fbs = 1 if fbs == "Yes" else 0

restecg_dict = {
    "Normal": 0,
    "ST-T Wave Abnormality": 1,
    "Left Ventricular Hypertrophy": 2
}
restecg = st.selectbox("Resting ECG", list(restecg_dict.keys()))
restecg = restecg_dict[restecg]

thalach = st.number_input("Max Heart Rate Achieved", value=150)

exang = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
exang = 1 if exang == "Yes" else 0

oldpeak = st.number_input("Oldpeak (ST Depression)", value=1.0)

slope_dict = {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}
slope = st.selectbox("Slope of ST Segment", list(slope_dict.keys()))
slope = slope_dict[slope]

ca = st.selectbox("Number of Major Vessels", [0, 1, 2, 3])

thal_dict = {
    "Normal": 1,
    "Fixed Defect": 2,
    "Reversible Defect": 3
}
thal = st.selectbox("Thalassemia", list(thal_dict.keys()))
thal = thal_dict[thal]

# Prediction
if st.button("Predict"):
    input_data = np.array([[age, sex, cp, trestbps, chol, fbs,
                            restecg, thalach, exang, oldpeak,
                            slope, ca, thal]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High chance of Heart Disease")
    else:
        st.success("✅ Low chance of Heart Disease")