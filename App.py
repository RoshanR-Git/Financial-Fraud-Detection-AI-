import streamlit as st
import pandas as pd
import joblib
from datetime import datetime


st.set_page_config(page_title="Fraud Detector", page_icon="💳", layout="centered")

# Load model
try:
    model = joblib.load("lightgbm_fraud_model.pkl")
    st.sidebar.success("✅ Model loaded successfully")
except Exception as e:
    st.sidebar.error(f"❌ Failed to load model: {e}")
    st.stop()

st.markdown("""
<style>
/* Entire App Background */
.stApp {
    background-color: #0b1e3f;
    color: #ffffff;
    font-family: 'Segoe UI', sans-serif;
}

/* Header and Toolbar */
header[data-testid="stHeader"] {
    background-color: #0b1e3f;
    color: #ffffff;
    border-bottom: 1px solid #4da8da;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #102c57;
    border-right: 1px solid #4da8da;
    color: #ffffff;
}

/* Headings */
h1, h2, h3 {
    color: #4da8da;
    font-weight: 600;
    margin-top: 1rem;
}

/* Form Container */
.stForm {
    background-color: #132c4e;
    padding: 30px;
    border-radius: 14px;
    box-shadow: 0 0 15px rgba(77,168,218,0.3);
}

/* Input Fields */
input, select, textarea {
    background-color: #ffffff !important;
    color: #000000 !important;
    border-radius: 6px !important;
    border: 1px solid #4da8da !important;
    padding: 10px !important;
    font-size: 0.95rem !important;
}

/* Labels */
label {
    color: #ffffff !important;
    font-weight: 500;
    font-size: 0.9rem;
}

/* Buttons */
.stButton button {
    background-color: #3b8bbd;
    color: #ffffff;
    font-weight: bold;
    border-radius: 8px;
    padding: 0.6em 1.2em;
    border: none;
    transition: 0.3s ease;
}
.stButton button:hover {
    background-color: #3b8bbd;
    transform: scale(1.05);
}

/* Alert Boxes */
div[data-testid="stNotification"][class*="stSuccess"],
div[data-testid="stNotification"][class*="stWarning"],
div[data-testid="stNotification"][class*="stError"] {
    background-color: #1c3c6e !important;
    color: #ffffff !important;
    border-left: 5px solid #4da8da !important;
    font-weight: bold;
}

/* Markdown Text */
.stMarkdown {
    color: #ffffff;
    font-size: 1rem;
}
</style>
""", unsafe_allow_html=True)


# App title
st.markdown("## 💳 Online Payment Fraud Detection")
st.markdown("Enter transaction details below to check for potential fraud.")

# Input form
with st.form("fraud_form"):
    col1, col2 = st.columns(2)
    with col1:
        step = st.number_input("🕒 Step", min_value=1)
        transaction_type = st.selectbox("🔁 Transaction Type", ["TRANSFER", "CASH_OUT", "PAYMENT", "DEBIT", "CASH_IN"])
        amount = st.number_input("💰 Amount", min_value=0.0)
        nameOrig = st.text_input("👤 Sender ID", value="C123456789")
        oldbalanceOrg = st.number_input("🏦 Sender's Old Balance", min_value=0.0)
        newbalanceOrig = st.number_input("📉 Sender's New Balance", min_value=0.0)
    with col2:
        nameDest = st.text_input("👤 Receiver ID", value="C987654321")
        oldbalanceDest = st.number_input("🏦 Receiver's Old Balance", min_value=0.0)
        newbalanceDest = st.number_input("📈 Receiver's New Balance", min_value=0.0)
        isFlaggedFraud = st.selectbox("🚩 Flagged Fraud?", [0, 1])

    submitted = st.form_submit_button("🚨 Check for Fraud")

# Prediction logic
if submitted:
    type_map = {"TRANSFER": 0, "CASH_OUT": 1, "PAYMENT": 2, "DEBIT": 3, "CASH_IN": 4}
    type_encoded = type_map.get(transaction_type, 0)

    input_data = pd.DataFrame([{
        "step": step,
        "type": type_encoded,
        "amount": amount,
        "nameOrig": 0,  # placeholder encoding
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "nameDest": 0,  # placeholder encoding
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest,
        "isFlaggedFraud": isFlaggedFraud
    }])

    st.write("📦 Input Data Preview:", input_data)
    st.caption(f"🕒 Prediction made at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    try:
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]

        if probability > 0.2:
            st.error(f"🚨 Fraudulent Transaction Detected\nConfidence: {probability:.2%}")
        elif prediction == 1:
            st.warning(f"⚠️ Model flagged this as fraud, but confidence is low: {probability:.2%}")
        else:
            st.success(f"✅ Transaction is Legitimate\nConfidence: {(1 - probability):.2%}")
    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
