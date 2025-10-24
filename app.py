import streamlit as st
import numpy as np
import pickle

# Load saved model
Model = pickle.load(open('model.pkl', 'rb'))

st.title("🎯 Sonar Rock vs Mine Prediction")

input_data = st.text_input("Enter 60 comma-separated values:")

if st.button("Predict"):
    try:
        data = np.array(list(map(float, input_data.split(',')))).reshape(1, -1)
        pred = Model.predict(data)
        st.success(f"Prediction: {'🪨 Rock' if pred[0] == 'R' else '💣 Mine'}")
    except:
        st.error("⚠️ Please enter exactly 60 numeric values separated by commas.")
