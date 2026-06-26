# 1. IMPORTS
import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 2. LOAD DATA
df = pd.read_csv("data/cardekho_dataset.csv")

# 3. CLEANING

# Remove useless column
df = df.drop(['Unnamed: 0'], axis=1)

# Fix brand inconsistency
df['brand'] = df['brand'].str.lower().str.strip()

# Remove units
df['mileage'] = df['mileage'].astype(str).str.replace(' kmpl', '').str.replace(' km/kg', '')
df['engine'] = df['engine'].astype(str).str.replace(' CC', '')
df['max_power'] = df['max_power'].astype(str).str.replace(' bhp', '')

# Convert to numeric
df['mileage'] = pd.to_numeric(df['mileage'], errors='coerce')
df['engine'] = pd.to_numeric(df['engine'], errors='coerce')
df['max_power'] = pd.to_numeric(df['max_power'], errors='coerce')

# Drop unnecessary columns
df = df.drop(['car_name', 'model'], axis=1)

# Handle missing values
df = df.dropna()

# Encode categorical
df = pd.get_dummies(df, drop_first=True)

# 4. FEATURES & TARGET
X = df.drop('selling_price', axis=1)
y = df['selling_price']

# 5. SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. MODEL (Tuned)
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=15,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# 7. EVALUATION
y_pred = model.predict(X_test)

print("\nPerformance:")
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

# 8. SAVE MODEL
pickle.dump(model, open("rf_model.pkl", "wb"))
# SAVE COLUMN STRUCTURE
pickle.dump(X.columns, open("model_columns.pkl", "wb"))

# 9. SAMPLE PREDICTION
sample = X_test.iloc[[0]]
print("\nSample Prediction:", model.predict(sample))