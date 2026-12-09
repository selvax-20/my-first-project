
import pandas as pd
import streamlit as st
from supabase import create_client


# Supabase connection settings
url = st.secrets["supabase"]["url"]
key = st.secrets["supabase"]["key"]


# Create an authenticated client for each request
def get_user_client(access_token):
    client = create_client(url, key)
    client.postgrest.auth(access_token)
    return client


# Supabase table is already created
def initialize_database():
    pass


# Add transaction
def add_transaction(
    date, description, category, transaction_type, amount, access_token, user_id
):
    client = get_user_client(access_token)

    client.table("transactions").insert({
        "date": str(date),
        "description": description,
        "category": category,
        "type": transaction_type,
        "amount": float(amount),
        "user_id": user_id
    }).execute()


# Retrieve only the logged-in user's transactions
def get_transactions(access_token, user_id):
    client = get_user_client(access_token)

    response = (
        client.table("transactions")
        .select("id, date, description, category, type, amount")
        .eq("user_id", user_id)
        .order("id", desc=True)
        .execute()
    )

    return pd.DataFrame(
        response.data,
        columns=["id", "date", "description", "category", "type", "amount"]
    )


# Delete one transaction
def delete_transaction(transaction_id, access_token, user_id):
    client = get_user_client(access_token)

    client.table("transactions").delete().eq(
        "id", int(transaction_id)
    ).eq(
        "user_id", user_id
    ).execute()
