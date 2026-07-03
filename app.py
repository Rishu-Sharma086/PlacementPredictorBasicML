import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("Placement Predictor")

iq = st.number_input("Enter IQ", 0, 200)
cgpa = st.number_input("Enter CGPA", 0.0, 10.0)

if st.button("Predict"):

    input_data = scaler.transform([[cgpa, iq]])

    result = model.predict(input_data)

    if result[0] == 1:
        st.success("Placement Hoga")
    else:
        st.error("Placement Nahi Hoga")