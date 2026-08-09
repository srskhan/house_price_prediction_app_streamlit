import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="House Price Predictor", page_icon="🏠", layout="wide")

# CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

div.block-container {
    padding-top: 2rem;
}

.stButton > button {
    background-color: #4CAF50;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    height: 3em;
    width: 250px;
}

.prediction-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #e8f5e9;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: #1b5e20;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# Load
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# Title
st.markdown("<h1 style='text-align:center;'>🏠 House Price Prediction App</h1>", unsafe_allow_html=True)
st.write("### Fill in the property details below")

# Add spacing
col1, spacer, col2 = st.columns([5, 1, 5])

with col1:
    area = st.number_input("Area (sq ft)", value=5000)
    bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5, 6])
    bathrooms = st.selectbox("Bathrooms", [1, 2, 3, 4])
    stories = st.selectbox("Stories", [1, 2, 3, 4])
    parking = st.selectbox("Parking", [0, 1, 2, 3])
    furnishingstatus = st.selectbox("Furnishing", ["furnished", "semi-furnished", "unfurnished"])
    

with col2:
    mainroad = st.radio("Main Road", ["Yes", "No"], horizontal=True)
    guestroom = st.radio("Guest Room", ["Yes", "No"], horizontal=True)
    basement = st.radio("Basement", ["Yes", "No"], horizontal=True)
    hotwaterheating = st.radio("Hot Water Heating", ["Yes", "No"], horizontal=True)
    airconditioning = st.radio("Air Conditioning", ["Yes", "No"], horizontal=True)
    prefarea = st.radio("Preferred Area", ["Yes", "No"], horizontal=True)
    

# Center button
left, center, right = st.columns([2, 2, 2])

with center:
    predict = st.button("🔍 Predict Price")

if predict:
    mainroad = 1.0 if mainroad == "Yes" else 0.0
    guestroom = 1.0 if guestroom == "Yes" else 0.0
    basement = 1.0 if basement == "Yes" else 0.0
    hotwaterheating = 1.0 if hotwaterheating == "Yes" else 0.0
    airconditioning = 1.0 if airconditioning == "Yes" else 0.0
    prefarea = 1.0 if prefarea == "Yes" else 0.0

    furnishing_map = {
        "furnished": 0.0,
        "semi-furnished": 1.0,
        "unfurnished": 2.0
    }
    furnishingstatus = furnishing_map[furnishingstatus]

    input_data = np.array([[area, bedrooms, bathrooms, stories,
                            mainroad, guestroom, basement,
                            hotwaterheating, airconditioning,
                            parking, prefarea, furnishingstatus]])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    st.markdown(
        f"<div class='prediction-box'>💰 Predicted Price: {prediction[0]:,.2f}</div>",
        unsafe_allow_html=True
    )