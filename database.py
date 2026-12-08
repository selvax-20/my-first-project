
import sqlite3
import pandas as pd

DB_NAME = "finsight.db"


# Connect to database
def get_connection():
    return sqlite3.connect(DB_NAME)


# Create transactions table
def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            type TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)

    conn.commit()

    # Add sample data only when database is empty
    count = conn.execute(
        "SELECT COUNT(*) FROM transactions"
    ).fetchone()[0]

    if count == 0:
        sample_data = [
            ("2026-12-01", "Salary", "Income", "Income", 35000),
            ("2026-12-02", "Food", "Food", "Expense", 2500),
            ("2026-12-03", "Transport", "Transport", "Expense", 800)
        ]

        conn.executemany("""
            INSERT INTO transactions
            (date, description, category, type, amount)
            VALUES (?, ?, ?, ?, ?)
        """, sample_data)

        conn.commit()

    conn.close()


# Add transaction
def add_transaction(date, description, category, transaction_type, amount):
    conn = get_connection()

    conn.execute("""
        INSERT INTO transactions
        (date, description, category, type, amount)
        VALUES (?, ?, ?, ?, ?)
    """, (str(date), description, category, transaction_type, amount))

    conn.commit()
    conn.close()


# Retrieve all transactions
def get_transactions():
    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM transactions ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


# Delete one transaction
def delete_transaction(transaction_id):
    conn = get_connection()

    conn.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    conn.commit()
    conn.close()
