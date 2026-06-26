# 🚗 Car Price Predictor using Machine Learning

## Overview

Car Price Predictor is a Machine Learning application that estimates the resale value of a used car based on its specifications. Users can enter details such as vehicle age, kilometers driven, mileage, engine capacity, fuel type, seller type, transmission, and brand to receive an instant price prediction.

The project uses a trained Random Forest Regression model and provides a simple web interface using Streamlit.

---

## Features

* Predicts used car prices instantly
* Interactive Streamlit web interface
* Machine Learning model trained on real car data
* Supports multiple brands
* Considers important vehicle attributes
* Fast and user-friendly interface

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* Joblib

---

## Dataset

The model is trained using the **CarDekho Used Car Dataset**, which contains information such as:

* Vehicle Age
* Kilometers Driven
* Mileage
* Engine Capacity
* Maximum Power
* Number of Seats
* Fuel Type
* Seller Type
* Transmission Type
* Brand
* Selling Price

---

## Project Structure

```text
Car-Price-Predictor/
│
├── app.py
├── model/
│   ├── train.py
│   └── predict.py
├── data/
│   └── cardekho_dataset.csv
├── rf_model.pkl
├── model_columns.pkl
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/Car-Price-Predictor.git
cd Car-Price-Predictor
```

### Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn joblib
```

---

## Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

If it doesn't, open:

```text
http://localhost:8501
```

---

## How It Works

1. Enter the vehicle details.
2. Click **Predict Price**.
3. The input is preprocessed.
4. The trained Random Forest model predicts the resale value.
5. The estimated selling price is displayed instantly.

---

## Future Enhancements

* Support more vehicle brands
* Upload car images
* Deep Learning-based prediction
* Price trend visualization
* Model retraining with new datasets
* Deploy on Streamlit Cloud

---

## Requirements

* Python 3.10+
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Joblib

---

## License

This project is developed for educational and learning purposes.
