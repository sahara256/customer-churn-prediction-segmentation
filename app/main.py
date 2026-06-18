from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

# Load deployment model
model = joblib.load("model/deploy_churn_model.pkl")


class CustomerData(BaseModel):
    tenure_months: float
    monthly_charges: float
    total_charges: float
    cltv: float

    contract_one_year: int
    contract_two_year: int

    internet_service_fiber_optic: int
    internet_service_no: int

    payment_credit_card: int
    payment_electronic_check: int
    payment_mailed_check: int


@app.get("/")
def home():
    return {
        "message": "Customer Churn Prediction API Running"
    }


@app.get("/model-info")
def model_info():
    return {
        "status": "Deployment Model Loaded Successfully"
    }


@app.post("/predict")
def predict(data: CustomerData):

    input_df = pd.DataFrame([{
        "Tenure Months": data.tenure_months,
        "Monthly Charges": data.monthly_charges,
        "Total Charges": data.total_charges,
        "CLTV": data.cltv,

        "Contract_One year": data.contract_one_year,
        "Contract_Two year": data.contract_two_year,

        "Internet Service_Fiber optic":
            data.internet_service_fiber_optic,

        "Internet Service_No":
            data.internet_service_no,

        "Payment Method_Credit card (automatic)":
            data.payment_credit_card,

        "Payment Method_Electronic check":
            data.payment_electronic_check,

        "Payment Method_Mailed check":
            data.payment_mailed_check
    }])

    prediction = model.predict(input_df)[0]

    probability = float(
        model.predict_proba(input_df)[0][1]
    )

    return {
        "churn_prediction": int(prediction),
        "churn_probability": round(probability * 100, 2)
    }