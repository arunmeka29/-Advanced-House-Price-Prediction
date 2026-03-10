# 🏠 Advanced House Price Prediction

## 🌐 Live Application

🔗 **Streamlit App:**
https://advancedhousepriceprediction.streamlit.app/

This interactive web application allows users to **predict house sale prices** based on important house features such as **Total Area and House Age**.

---

# 📌 Project Overview

This project builds a **Machine Learning model to predict house prices** using the **Ames Housing Dataset**.
The model is trained using **Linear Regression** and deployed as an interactive **Streamlit web application**.

Predicting housing prices is a common machine learning problem where algorithms estimate property values based on features like area, construction year, and other house characteristics. ([GeeksforGeeks][1])

---

# 📊 Dataset

Dataset used: **Ames Housing Dataset**

Source:
https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques

Dataset details:

* **1460 rows**
* **81 features**
* Target column: **SalePrice**

The dataset contains detailed information about houses such as structure, location, and condition.

---

# ⚙️ Project Workflow

## 1️⃣ Data Preprocessing

* Loaded dataset using **Pandas**
* Identified missing values
* Handled missing values using:

  * **Median** for numerical columns
  * **Mode** for categorical columns
* Removed columns with excessive missing values

---

## 2️⃣ Feature Engineering

Two new features were created:

**TotalArea**

```
TotalArea = Basement + 1st Floor + 2nd Floor
```

**HouseAge**

```
HouseAge = CurrentYear − YearBuilt
```

These engineered features help improve the model’s prediction capability.

---

## 3️⃣ Model Training

A **Linear Regression model** from **Scikit-learn** was used.

Steps:

* Selected features:

  * `TotalArea`
  * `HouseAge`
* Split dataset into **training and testing sets**
* Trained the model using training data

---

## 4️⃣ Model Evaluation

The model performance was evaluated using:

**RMSE (Root Mean Squared Error)**
Measures average prediction error.

**R² Score (Coefficient of Determination)**
Measures how well the model explains the variance in the target variable.

Results obtained:

```
RMSE ≈ 44706
R² Score ≈ 0.739
```

This means the model explains about **73.9% of house price variation**.

---

# 🚀 Deployment

The trained machine learning model was deployed using **Streamlit**, which allows easy creation of interactive web applications for machine learning models. ([Medium][2])

Users can:

* Enter **Total Area**
* Enter **House Age**
* Click **Predict**
* Instantly receive the **predicted house price**

---

# 🖥️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Matplotlib
  

---

# 📂 Project Structure

```
Advanced-House-Price-Prediction
│
├── app.py
├── train.csv
├── requirements.txt
├── README.md
```

---

# ▶️ How to Run Locally

Install required libraries:

```
pip install pandas numpy scikit-learn streamlit
```

Run the Streamlit application:

```
streamlit run app.py
```

---

# 📈 Future Improvements

* Use more features for better accuracy
* Apply advanced models such as:

  * Random Forest
  * Gradient Boosting
  * XGBoost
* Improve Streamlit UI design
* Deploy the application on cloud platforms

---

# 👨‍💻 Author

**Arun**
