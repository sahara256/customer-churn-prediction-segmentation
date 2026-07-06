# 📊 Customer Churn Prediction & Customer Segmentation

## 📌 Project Overview

Customer retention is one of the biggest challenges faced by telecom companies. Losing existing customers directly impacts business revenue and growth.

This project predicts whether a customer is likely to **churn (leave the company)** using Machine Learning and segments customers into meaningful groups using clustering techniques. The solution also provides a REST API and an interactive dashboard for real-time predictions.

---

# 🎯 Problem Statement

Telecom companies lose customers due to various factors such as high monthly charges, contract type, service quality, and customer satisfaction. Identifying customers who are likely to leave in advance enables businesses to take proactive retention strategies.

The objective of this project is to:

* Predict customer churn using Machine Learning.
* Segment customers based on their behavior.
* Help businesses improve customer retention.
* Provide an interactive dashboard for prediction.

---

# 🚀 Features

* Customer Churn Prediction
* Customer Segmentation
* Exploratory Data Analysis (EDA)
* Data Cleaning & Preprocessing
* Feature Engineering
* MLflow Experiment Tracking
* FastAPI REST API
* Streamlit Dashboard
* Git & GitHub Integration

---

# 📂 Dataset

**Dataset:** Telco Customer Churn Dataset

The dataset contains customer information including:

* Customer Tenure
* Monthly Charges
* Total Charges
* Contract Type
* Internet Service
* Payment Method
* Customer Lifetime Value (CLTV)
* Churn Status

---

# 🛠️ Tech Stack

| Category             | Technologies          |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Data Analysis        | Pandas, NumPy         |
| Visualization        | Matplotlib, Seaborn   |
| Machine Learning     | Scikit-Learn, XGBoost |
| Clustering           | K-Means               |
| Experiment Tracking  | MLflow                |
| Backend              | FastAPI               |
| Frontend             | Streamlit             |
| Model Saving         | Joblib                |
| Version Control      | Git & GitHub          |

---

# 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── Data/
│   ├── raw/
│   └── processed/
│
├── Notebooks/
│   ├── 01_EDA_Cleaning.ipynb
│   ├── 02_Feature_Engineering_Model.ipynb
│   └── 03_Segmentation_MLflow.ipynb
│
├── model/
│   ├── churn_model.pkl
│   └── deploy_churn_model.pkl
│
├── app/
│   └── main.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Project Workflow

```
Dataset
    ↓
Exploratory Data Analysis (EDA)
    ↓
Data Cleaning
    ↓
Feature Engineering
    ↓
Model Training (Logistic Regression & XGBoost)
    ↓
Customer Segmentation (K-Means)
    ↓
MLflow Experiment Tracking
    ↓
FastAPI Backend
    ↓
Streamlit Dashboard
```

---

# 🤖 Machine Learning Models

## Logistic Regression

* Used as the baseline classification model.
* Compared with XGBoost.

## XGBoost

* Final model used for customer churn prediction.
* Predicts whether a customer is likely to churn.

## K-Means Clustering

* Used for customer segmentation.
* Groups customers based on spending and tenure.

---

# 📊 Customer Segmentation

The K-Means algorithm divides customers into four groups:

* High Spending New Customers
* Premium Loyal Customers
* Long-Term Low Value Customers
* New Low Engagement Customers

These segments help businesses design targeted marketing and retention strategies.

---

# 📈 MLflow

MLflow was used to:

* Track experiments
* Store parameters
* Compare model runs
* Log metrics
* Improve reproducibility

Logged metrics include:

* Algorithm
* Number of Clusters
* Inertia
* Silhouette Score

---

# 🌐 FastAPI

FastAPI provides a REST API for real-time churn prediction.

### Endpoints

### GET /

Returns API status.

### GET /model-info

Returns model information.

### POST /predict

Accepts customer details and predicts churn probability.

---

# 💻 Streamlit Dashboard

The Streamlit application allows users to:

* Enter customer details
* Predict customer churn
* View churn probability
* Receive prediction instantly through a simple interface

---

# 📊 Results

* Successfully built an end-to-end Machine Learning pipeline.
* Implemented customer churn prediction using XGBoost.
* Performed customer segmentation using K-Means.
* Tracked experiments using MLflow.
* Developed FastAPI backend for prediction.
* Created an interactive Streamlit dashboard.

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/sahara256/customer-churn-prediction-segmentation.git
```

Navigate to the project:

```bash
cd customer-churn-prediction-segmentation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run FastAPI

```bash
uvicorn app.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

# ▶️ Run Streamlit

```bash
streamlit run dashboard/streamlit_app.py
```

---

# 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Exploratory Data Analysis
* Data Cleaning
* Feature Engineering
* Machine Learning Model Development
* Customer Segmentation
* Model Evaluation
* MLflow Experiment Tracking
* API Development with FastAPI
* Dashboard Development with Streamlit
* Git & GitHub

---

# 🔮 Future Improvements

* Deploy the application to the cloud
* Add authentication
* Connect to a live database
* Real-time customer monitoring
* Advanced visualization dashboard
* Hyperparameter tuning
* CI/CD pipeline integration

---

# 👩‍💻 Author

**Sahara M**

B.Tech – Artificial Intelligence & Data Science

GitHub: https://github.com/sahara256

---

## ⭐ If you found this project useful, please consider giving it a star on GitHub!
