
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Training dataset
training_data = [
    ("swiggy food order", "Food"),
    ("restaurant dinner", "Food"),
    ("grocery vegetables", "Food"),
    ("pizza burger", "Food"),
    ("coffee tea", "Food"),

    ("uber ride", "Transport"),
    ("uber travel", "Transport"),
    ("uber trip", "Transport"),
    ("uber cab", "Transport"),
    ("ola ride", "Transport"),
    ("ola cab", "Transport"),
    ("rapido ride", "Transport"),
    ("bus ticket", "Transport"),
    ("train ticket", "Transport"),
    ("petrol fuel", "Transport"),
    ("taxi cab", "Transport"),
    ("auto rickshaw", "Transport"),
    ("metro ticket", "Transport"),
    ("flight ticket", "Transport"),

    ("amazon shopping", "Shopping"),
    ("clothes purchase", "Shopping"),
    ("online shopping", "Shopping"),
    ("shoes purchase", "Shopping"),
    ("mobile accessories", "Shopping"),

    ("college tuition fees", "Education"),
    ("school fees", "Education"),
    ("online course", "Education"),
    ("books purchase", "Education"),
    ("exam fees", "Education"),

    ("electricity bill", "Bills"),
    ("water bill", "Bills"),
    ("internet bill", "Bills"),
    ("mobile recharge", "Bills"),
    ("gas bill", "Bills"),

    ("movie ticket", "Entertainment"),
    ("concert ticket", "Entertainment"),
    ("gaming subscription", "Entertainment"),
    ("music subscription", "Entertainment"),
    ("cinema ticket", "Entertainment"),

    ("hospital bill", "Healthcare"),
    ("medical tablets", "Healthcare"),
    ("doctor consultation", "Healthcare"),
    ("pharmacy medicine", "Healthcare"),
    ("health checkup", "Healthcare"),

        # Additional Food examples
    ("swiggy lunch", "Food"),
    ("zomato order", "Food"),
    ("hotel breakfast", "Food"),
    ("restaurant bill", "Food"),
    ("snacks purchase", "Food"),

    # Additional Transport examples
    ("ola taxi fare", "Transport"),
    ("rapido bike taxi", "Transport"),
    ("metro travel", "Transport"),
    ("auto fare", "Transport"),
    ("airport cab", "Transport"),

    # Additional Shopping examples
    ("flipkart purchase", "Shopping"),
    ("amazon electronics", "Shopping"),
    ("online clothes order", "Shopping"),
    ("shopping mall purchase", "Shopping"),
    ("supermarket shopping", "Shopping"),

    # Additional Education examples
    ("college semester fees", "Education"),
    ("university exam fees", "Education"),
    ("textbook purchase", "Education"),
    ("tuition payment", "Education"),
    ("coding course fee", "Education"),

    # Additional Bills examples
    ("electricity payment", "Bills"),
    ("water tax payment", "Bills"),
    ("wifi recharge", "Bills"),
    ("mobile postpaid bill", "Bills"),
    ("cylinder gas bill", "Bills"),

    # Additional Entertainment examples
    ("movie booking", "Entertainment"),
    ("netflix monthly plan", "Entertainment"),
    ("concert booking", "Entertainment"),
    ("gaming purchase", "Entertainment"),
    ("music streaming plan", "Entertainment"),

    # Additional Healthcare examples
    ("doctor appointment", "Healthcare"),
    ("medical shop purchase", "Healthcare"),
    ("hospital charges", "Healthcare"),
    ("blood test payment", "Healthcare"),
    ("health insurance payment", "Healthcare"),
]

# Separate descriptions and categories
X = [item[0] for item in training_data]
y = [item[1] for item in training_data]

# Create ML pipeline
model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# Train the model
model.fit(X, y)


# Predict transaction category
def predict_category(description):

    probabilities = model.predict_proba([description])[0]

    best_index = probabilities.argmax()

    category = model.classes_[best_index]

    confidence = probabilities[best_index] * 100

    # Avoid unreliable automatic suggestions
    if confidence < 25:
        return "Other", confidence

    return category, confidence


# Test the model
if __name__ == "__main__":

    test_transactions = [
        "Swiggy food order",
        "Uber ride",
        "Amazon shopping",
        "College fees",
        "Electricity bill"
    ]

    for transaction in test_transactions:

        category, confidence = predict_category(transaction)

        print("Transaction:", transaction)
        print("Predicted Category:", category)
        print("Confidence:", round(confidence, 2), "%")
        print("--------------------------")
