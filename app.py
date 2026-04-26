import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("house_model.pkl", "rb"))

st.title("🏠 House Price Prediction App")

st.write("Enter house details:")

# Input fields
area = st.number_input("Living Area (sq ft)")
rooms = st.number_input("Number of Rooms")
year = st.number_input("Year Built")

# Predict button
if st.button("Predict Price"):
    
    input_data = np.array([[area, rooms, year]])
    
    prediction = model.predict(input_data)
    
    st.success(f"Estimated Price: ${prediction[0]:,.2f}")