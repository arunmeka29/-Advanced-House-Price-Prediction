import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("train.csv")

# Feature engineering
df['TotalArea'] = df['TotalBsmtSF'] + df['1stFlrSF'] + df['2ndFlrSF']
df['HouseAge'] = 2026 - df['YearBuilt']

# Prepare data
X = df[['TotalArea','HouseAge']]
y = df['SalePrice']

# Train model
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

# Streamlit UI
st.title("House Price Prediction")

total_area = st.number_input("Enter Total Area")
house_age = st.number_input("Enter House Age")

if st.button("Predict"):
    prediction = model.predict([[total_area,house_age]])
    st.success(f"Predicted House Price: {prediction[0]:,.2f}")