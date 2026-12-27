
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="FraudGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Load trained model
model = joblib.load("models/fraud_detection_model.pkl")
features = joblib.load("models/model_features.pkl")

# Application title
st.title("🛡️ FraudGuard AI")
st.subheader("AI-Powered Financial Fraud Detection")
st.write("Intelligent Transaction Analytics System")

# Navigation
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analytics", "Single Prediction", "Batch Prediction", "Model Performance"]
)

# Dashboard
if page == "Dashboard":

    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Training Records", "500,000")
    col2.metric("ML Algorithm", "Random Forest")
    col3.metric("Fraud Detection", "Enabled")

    st.info(
        "FraudGuard AI analyzes financial transactions "
        "and identifies potentially fraudulent activities."
    )

# Single Prediction
elif page == "Single Prediction":

    st.header("Single Transaction Prediction")

    with st.form("prediction_form"):

        transaction_type = st.selectbox(
            "Transaction Type",
            ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
        )

        amount = st.number_input("Transaction Amount", min_value=0.0)
        time_step = st.number_input("Time Step", min_value=0, step=1)

        sender_before = st.number_input("Sender Balance Before", min_value=0.0)
        sender_after = st.number_input("Sender Balance After", min_value=0.0)

        receiver_before = st.number_input("Receiver Balance Before", min_value=0.0)
        receiver_after = st.number_input("Receiver Balance After", min_value=0.0)

        submitted = st.form_submit_button("Predict Transaction")

    if submitted:

        input_data = {
            "time_step": time_step,
            "transaction_amount": amount,
            "sender_balance_before": sender_before,
            "sender_balance_after": sender_after,
            "receiver_balance_before": receiver_before,
            "receiver_balance_after": receiver_after,
            "error_balance_sender": sender_before - amount - sender_after,
            "error_balance_receiver": receiver_before + amount - receiver_after
        }

        for t in ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]:
            input_data[f"transaction_type_{t}"] = int(transaction_type == t)

        input_df = pd.DataFrame([input_data]).reindex(
            columns=features,
            fill_value=0
        )

        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1]

        st.metric("Fraud Risk Score", f"{probability * 100:.2f}%")

        if prediction == 1:
            st.error("Potential Fraudulent Transaction Detected")
        else:
            st.success("Transaction Classified as Legitimate")

# Batch Prediction
elif page == "Batch Prediction":

    st.header("Batch Transaction Analysis")

    uploaded_file = st.file_uploader(
        "Upload Transaction CSV",
        type=["csv"]
    )

    if uploaded_file:

        data = pd.read_csv(uploaded_file)
        st.dataframe(data.head())

        if st.button("Analyze Transactions"):

            required = [
                "time_step",
                "transaction_type",
                "transaction_amount",
                "sender_balance_before",
                "sender_balance_after",
                "receiver_balance_before",
                "receiver_balance_after"
            ]

            if not all(col in data.columns for col in required):

                st.error("Required transaction columns are missing.")

            else:

                data["error_balance_sender"] = (
                    data["sender_balance_before"]
                    - data["transaction_amount"]
                    - data["sender_balance_after"]
                )

                data["error_balance_receiver"] = (
                    data["receiver_balance_before"]
                    + data["transaction_amount"]
                    - data["receiver_balance_after"]
                )

                data = pd.get_dummies(
                    data,
                    columns=["transaction_type"],
                    dtype=int
                )

                X = data.reindex(columns=features, fill_value=0)

                data["fraud_prediction"] = model.predict(X)

                data["fraud_risk_score"] = (
                    model.predict_proba(X)[:, 1] * 100
                ).round(2)

                data["fraud_status"] = np.where(
                    data["fraud_prediction"] == 1,
                    "Fraud",
                    "Legitimate"
                )

                st.success("Transaction analysis completed!")

                st.dataframe(data.head(100))

                st.download_button(
                    "Download Results",
                    data.to_csv(index=False).encode("utf-8"),
                    "fraud_detection_results.csv",
                    "text/csv"
                )

# Model Performance
elif page == "Analytics":
    st.header("Transaction Analytics")

    summary = pd.read_csv("reports/analytics_summary.csv")
    type_analysis = pd.read_csv("reports/transaction_type_analysis.csv")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Transactions", "500,000")
    col2.metric("Fraud Cases", "233")
    col3.metric("Fraud Percentage", "0.0466%")

    st.subheader("Transaction Type Analysis")
    st.dataframe(type_analysis, use_container_width=True)

    st.subheader("Fraud Cases by Transaction Type")
    st.bar_chart(
        type_analysis.set_index("transaction_type")["fraud_transactions"]
    )

    st.subheader("Transaction Distribution")
    st.bar_chart(
        type_analysis.set_index("transaction_type")["total_transactions"]
    )
elif page == "Model Performance":

    st.header("Model Performance")

    comparison_path = "reports/final_model_comparison.csv"
    importance_path = "reports/feature_importance.csv"

    if os.path.exists(comparison_path):
        st.subheader("Model Comparison")
        st.dataframe(pd.read_csv(comparison_path))

    if os.path.exists(importance_path):
        st.subheader("Feature Importance")

        importance = pd.read_csv(importance_path)
        st.dataframe(importance)

        st.bar_chart(
            importance.set_index("feature")["importance"]
        )

st.sidebar.caption("FraudGuard AI | Academic Project")
