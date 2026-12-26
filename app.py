
import streamlit as st
import pandas as pd
import joblib

# Load AI Model
knn_model = joblib.load("AgriDrive_KNN_Model.pkl")

# Page Title
st.title("AgriDrive AI")
st.subheader("Smart Electric Tractor Operating Mode Classification")

st.write("Enter tractor operating details:")

# User Inputs
soil = st.number_input("Soil Moisture", 10, 90, 50)
current = st.number_input("Motor Current", 3, 20, 10)
speed = st.number_input("Tractor Speed", 2, 10, 5)

load = st.selectbox("Load", ["Low", "Medium", "High"])

battery = st.number_input("Battery Level (%)", 20, 100, 80)

# Convert Load into numbers
load_value = {"Low": 0, "Medium": 1, "High": 2}[load]

# Prediction Button
if st.button("Predict Operating Mode"):

    input_data = pd.DataFrame({
        "Soil_Moisture": [soil],
        "Motor_Current": [current],
        "Tractor_Speed": [speed],
        "Load": [load_value],
        "Battery_Level": [battery]
    })

    prediction = knn_model.predict(input_data)

    st.success("Predicted Operating Mode: " + prediction[0])
