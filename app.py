import streamlit as st
from model.predict import predict_price

st.title("🚗 Car Price Predictor")

# Inputs
vehicle_age = st.number_input("Vehicle Age", min_value=0)
km_driven = st.number_input("KM Driven", min_value=0)
mileage = st.number_input("Mileage")
engine = st.number_input("Engine (CC)")
max_power = st.number_input("Max Power")
seats = st.number_input("Seats", min_value=1)

brand = st.selectbox("Brand", ["maruti", "hyundai", "honda", "tata", "toyota"])
seller_type = st.selectbox("Seller Type", ["Individual", "Dealer"])
fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "LPG"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

if st.button("Predict Price"):
    input_data = {
        'vehicle_age': vehicle_age,
        'km_driven': km_driven,
        'mileage': mileage,
        'engine': engine,
        'max_power': max_power,
        'seats': seats,
        'brand': brand,
        'seller_type': seller_type,
        'fuel_type': fuel_type,
        'transmission_type': transmission
    }

    price = predict_price(input_data)

    st.success(f"Estimated Price: ₹ {int(price)}")