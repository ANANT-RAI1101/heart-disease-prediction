
import streamlit as st
import pickle
import numpy as np

# loading the model

model = pickle.load(open("model.pkl", "rb"))



st.title("Heart Disease Prediction")
st.write("Please answer the following 13 questions:")

# ---------------- ROW 1 ----------------
col1, col2, col3, col4 = st.columns(4)

age = col1.number_input("Age", min_value=1, max_value=120, value=45)
sex = col2.selectbox("Sex (0 = Female, 1 = Male)", [0, 1])
cp = col3.selectbox("Chest Pain Type (0-3)", [0, 1, 2, 3])
trestbps = col4.number_input("Resting Blood Pressure (mm Hg)", value=120)

# ---------------- ROW 2 ----------------
col5, col6, col7, col8 = st.columns(4)

chol = col5.number_input("Cholesterol (mg/dl)", value=200)
fbs = col6.selectbox("Fasting Blood Sugar > 120 mg/dl (1 = Yes, 0 = No)", [0, 1])
restecg = col7.selectbox("Resting ECG Results (0-2)", [0, 1, 2])
thalach = col8.number_input("Max Heart Rate Achieved", value=150)

# ---------------- ROW 3 ----------------
col9, col10, col11, col12, col13 = st.columns(5)

exang = col9.selectbox("Exercise Induced Angina (1 = Yes, 0 = No)", [0, 1])
oldpeak = col10.number_input("Oldpeak (ST Depression)", value=1.00)
slope = col11.selectbox("Slope of ST Segment (0-2)", [0, 1, 2])
ca = col12.selectbox("Number of Major Vessels colored by fluoroscopy? (0-3)", [0, 1, 2, 3])
thal = col13.selectbox("Thalassemia type? (1 = Normal, 2 = Fixed Defect, 3 = Reversible Defect)", [1, 2, 3])

input_data = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,thalach, exang, oldpeak, slope, ca, thal]])

if st.button("Predict"):
    prediction = model.predict(input_data)[0]

    if prediction == 0:
        st.error(" High risk of Heart Disease!!! - Consult Doctor")
    else:
        st.success("Low risk — No Heart Disease detected.")

