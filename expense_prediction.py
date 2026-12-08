
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Training dataset
data = {
    "description": [
        # Food
        "Swiggy food order", "Zomato dinner", "Restaurant bill",
        "Pizza order", "Coffee purchase", "Grocery food",
        "Lunch at hotel", "Breakfast", "Snacks purchase",
        "Swiggy dinner", "Food delivery",

        # Transport
        "Uber ride", "Ola taxi", "Bus ticket",
        "Train ticket", "Petrol filling", "Auto fare",
        "Metro ticket", "Cab booking", "Bike fuel",
        "Uber travel",

        # Shopping
        "Amazon shopping", "Flipkart order", "Clothes purchase",
        "Mobile purchase", "Shopping mall", "Online shopping",
        "Shoe purchase", "Electronics purchase", "Amazon order",

        # Education
        "College fees", "School fees", "Books purchase",
        "Online course", "Exam fees", "Tuition fees",
        "Notebook purchase", "Education materials",

        # Bills
        "Electricity bill", "Water bill", "Internet bill",
        "Mobile recharge", "Gas bill", "Telephone bill",
        "Wifi payment",

        # Entertainment
        "Movie ticket", "Netflix subscription", "Concert ticket",
        "Gaming purchase", "Music subscription", "Park ticket"
    ],

    "category": [
        "Food", "Food", "Food", "Food", "Food", "Food",
        "Food", "Food", "Food", "Food", "Food",

        "Transport", "Transport", "Transport", "Transport",
        "Transport", "Transport", "Transport", "Transport",
        "Transport", "Transport",

        "Shopping", "Shopping", "Shopping", "Shopping",
        "Shopping", "Shopping", "Shopping", "Shopping",
        "Shopping",

        "Education", "Education", "Education", "Education",
        "Education", "Education", "Education", "Education",

        "Bills", "Bills", "Bills", "Bills", "Bills",
        "Bills", "Bills",

        "Entertainment", "Entertainment", "Entertainment",
        "Entertainment", "Entertainment", "Entertainment"
    ]
}

df = pd.DataFrame(data)

# Create ML pipeline
model = Pipeline([
    ("vectorizer", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(df["description"], df["category"])

# Prediction function
def predict_expense(description):
    prediction = model.predict([description])
    confidence = model.predict_proba([description]).max() * 100

    return prediction[0], confidence


# Test predictions
print("FinSight AI - Expense Prediction")
print("--------------------------------")

while True:
    expense = input("\nEnter expense description (or exit): ")

    if expense.lower() == "exit":
        break

    category, confidence = predict_expense(expense)

    print("Predicted Category:", category)
    print("Confidence:", round(confidence, 2), "%")
