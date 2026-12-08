
import streamlit as st
import pandas as pd
import plotly.express as px
from supabase import create_client
from datetime import date

from ml_category import predict_category

# Connect to Supabase
url = st.secrets["supabase"]["url"]
key = st.secrets["supabase"]["key"]

supabase = create_client(url, key)

from database import (
    initialize_database,
    add_transaction,
    get_transactions,
    delete_transaction
)

st.set_page_config(
    page_title="FinSight AI",
    page_icon="static/icon-192.png",
    layout="wide"
)

# Initialize database
initialize_database()

st.image("static/finsight-logo.png", width=220)
st.title("FinSight AI")
st.caption("Your AI-powered companion for smarter financial decisions.")

# Add transaction
st.header("Add New Transaction")

with st.form("transaction_form"):

    description = st.text_input("Description")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    if transaction_type == "Income":
        categories = ["Salary", "Freelance", "Business", "Other"]
    else:
        categories = [
            "Auto-detect",
            "Food",
            "Transport",
            "Shopping",
            "Education",
            "Bills",
            "Entertainment",
            "Healthcare",
            "Other"
        ]

    category = st.selectbox("Category", categories)

    amount = st.number_input(
        "Amount (₹)",
        min_value=1.0,
        step=100.0
    )

    transaction_date = st.date_input(
        "Transaction Date",
        value=date.today()
    )

    submitted = st.form_submit_button("Add Transaction")

if submitted:
    if description.strip():

        if transaction_type == "Expense" and category == "Auto-detect":

            predicted_category, confidence = predict_category(
                description
            )

            category = predicted_category

            st.info(
                f"AI Prediction: {category} "
                f"(Confidence: {confidence:.2f}%)"
            )

        supabase.table("transactions").insert({
            "date": str(transaction_date),
            "description": description.strip(),
            "category": category,
            "type": transaction_type,
            "amount": amount
    }).execute()

        st.success("Transaction saved to database!")
        st.rerun()

    else:
        st.error("Please enter a description.")


# Retrieve transactions from database
df = get_transactions()

# Financial calculations
income = df.loc[
    df["type"] == "Income", "amount"
].sum()

expenses = df.loc[
    df["type"] == "Expense", "amount"
].sum()

savings = income - expenses

st.divider()

# Financial overview
st.header("Financial Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Income", f"₹{income:,.2f}")
col2.metric("Total Expenses", f"₹{expenses:,.2f}")
col3.metric("Net Savings", f"₹{savings:,.2f}")

# Expense analysis
st.header("Expense Analysis")

expense_df = df[df["type"] == "Expense"]

if not expense_df.empty:

    chart_data = (
        expense_df.groupby("category")["amount"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        chart_data,
        names="category",
        values="amount",
        hole=0.4,
        title="Expense Distribution"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.info("No expense transactions available.")

# Transaction history
st.header("Transaction History")

st.dataframe(df, width="stretch")

# Delete transaction
st.subheader("Delete Transaction")

if not df.empty:

    transaction_id = st.selectbox(
        "Select Transaction ID",
        df["id"].tolist()
    )

    if st.button("Delete Selected Transaction"):
        delete_transaction(int(transaction_id))
        st.success("Transaction deleted successfully!")
        st.rerun()

# Export transactions
st.subheader("Download Financial Report")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Transactions CSV",
    data=csv_data,
    file_name="finsight_transactions.csv",
    mime="text/csv"
)

st.success("FinSight AI database is connected!")
