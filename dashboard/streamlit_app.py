import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

# Title
st.title("📊 Customer Churn Prediction")
st.markdown("Predict whether a customer is likely to churn.")

# Input Fields
tenure = st.number_input(
    "Tenure Months",
    min_value=0,
    value=12
)

monthly = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=80.0
)

total = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=960.0
)

cltv = st.number_input(
    "CLTV",
    min_value=0.0,
    value=3000.0
)

contract = st.selectbox(
    "Contract",
    [
        "Month-to-Month",
        "One Year",
        "Two Year"
    ]
)

internet = st.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber Optic",
        "No"
    ]
)

payment = st.selectbox(
    "Payment Method",
    [
        "Credit Card",
        "Electronic Check",
        "Mailed Check"
    ]
)

# Predict Button
if st.button("🔮 Predict Churn"):

    payload = {
        "tenure_months": tenure,
        "monthly_charges": monthly,
        "total_charges": total,
        "cltv": cltv,

        "contract_one_year":
            1 if contract == "One Year" else 0,

        "contract_two_year":
            1 if contract == "Two Year" else 0,

        "internet_service_fiber_optic":
            1 if internet == "Fiber Optic" else 0,

        "internet_service_no":
            1 if internet == "No" else 0,

        "payment_credit_card":
            1 if payment == "Credit Card" else 0,

        "payment_electronic_check":
            1 if payment == "Electronic Check" else 0,

        "payment_mailed_check":
            1 if payment == "Mailed Check" else 0
    }

    try:

        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            churn = result["churn_prediction"]
            probability = result["churn_probability"]

            st.divider()

            st.metric(
                "Churn Probability",
                f"{probability}%"
            )

            if churn == 1:

                st.error(
                    f"⚠️ High Churn Risk ({probability}%)"
                )

                st.markdown("""
### Recommended Actions

- Offer retention discounts
- Assign customer success manager
- Review complaints and support tickets
- Provide personalized offers
                """)

            else:

                st.success(
                    f"✅ Low Churn Risk ({probability}%)"
                )

                st.markdown("""
### Recommended Actions

- Maintain customer engagement
- Promote premium plans
- Offer loyalty rewards
- Upsell additional services
                """)

        else:

            st.error(
                f"API Error: {response.status_code}"
            )

    except Exception as e:

        st.error(
            f"Could not connect to FastAPI server.\n\n{e}"
        )