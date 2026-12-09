
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from supabase import create_client
from ml_category import predict_category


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


# Supabase authentication connection
url = st.secrets["supabase"]["url"]
key = st.secrets["supabase"]["key"]

auth_client = create_client(url, key)

# Initialize login session
if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# Login and Signup
if not st.session_state.access_token:

    st.title("FinSight AI - User Account")

    auth_mode = st.radio(
        "Choose an option",
        ["Login", "Sign Up"]
    )

    email = st.text_input("Email Address")
    password = st.text_input(
        "Password",
        type="password"
    )

    if auth_mode == "Sign Up":

        if st.button("Create Account"):

            try:
                response = auth_client.auth.sign_up(
                    {
                        "email": email,
                        "password": password
                    },
                    options={
                        "email_redirect_to": "https://my-first-project-6rp6zwlqhctso2j5sjmpsx.streamlit.app"
                    }
                )

                st.success(
                    "Account created! Please verify your email, "
                    "then log in."
                )

            except Exception as e:
                st.error(f"Signup error: {e}")

    else:

        if st.button("Login"):

            try:
                response = auth_client.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                st.session_state.access_token = (
                    response.session.access_token
                )

                st.session_state.user_id = response.user.id

                st.success("Login successful!")
                st.rerun()

            except Exception as e:
                st.error(f"Login error: {e}")

    st.stop()

# Logout
if st.sidebar.button("Logout"):
    auth_client.auth.sign_out()
    st.session_state.access_token = None
    st.session_state.user_id = None
    st.rerun()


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
        try:
            add_transaction(
                transaction_date,
                description.strip(),
                category,
                transaction_type,
                amount,
                st.session_state.access_token,
                st.session_state.user_id
            )

            st.success("Transaction saved to Supabase!")
            st.rerun()

        except Exception as e:
            st.error(f"Database error: {e}")

    else:
        st.error("Please enter a description.")


# Retrieve transactions from database
df = get_transactions(
    st.session_state.access_token,
    st.session_state.user_id
)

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
        delete_transaction(
    int(transaction_id),
    st.session_state.access_token,
    st.session_state.user_id
)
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
