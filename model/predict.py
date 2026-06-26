# prediction.py

import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("rf_model.pkl", "rb"))

# -------- FUNCTION --------
def predict_price(input_data: dict):
    """
    input_data = {
        'vehicle_age': int,
        'km_driven': int,
        'mileage': float,
        'engine': float,
        'max_power': float,
        'seats': int,
        'brand': str,
        'seller_type': str,
        'fuel_type': str,
        'transmission_type': str
    }
    """

    # Convert input to DataFrame
    df = pd.DataFrame([input_data])
    
    df['brand'] = df['brand'].str.lower().str.strip()

    # One-hot encoding
    df = pd.get_dummies(df)

    # ⚠️ IMPORTANT: match training columns
    model_columns = pickle.load(open("model_columns.pkl", "rb"))

    df = df.reindex(columns=model_columns, fill_value=0)

    # Prediction
    prediction = model.predict(df)

    return prediction[0]


# -------- TEST RUN --------
if __name__ == "__main__":

    sample_input = {
        'vehicle_age': 10,
        'km_driven': 40000,
        'mileage': 15.0,
        'engine': 1000,
        'max_power': 80,
        'seats': 5,
        'brand': 'maruti',
        'seller_type': 'Individual',
        'fuel_type': 'Petrol',
        'transmission_type': 'Manual'
    }

    result = predict_price(sample_input)
    print(f"Estimated Price: ₹ {int(result)}")