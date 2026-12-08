# 💰 FinSight AI – Intelligent Personal Finance Analyzer

An AI-powered personal finance management application built using Python and Streamlit. FinSight AI helps users record income and expenses, monitor savings, visualize spending patterns, and automatically categorize expenses using Machine Learning.

## 🚀 Features

- **Transaction Management:** Add income and expense transactions.
- **AI Expense Categorization:** Automatically predict expense categories using Machine Learning.
- **Financial Overview:** View total income, total expenses, and net savings.
- **Expense Analysis:** Visualize spending distribution using interactive charts.
- **Transaction History:** View recorded financial transactions.
- **Delete Transactions:** Remove selected transactions.
- **CSV Export:** Download transaction records for further analysis.
- **SQLite Database:** Store transaction data locally.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- SQLite

## 📂 Project Structure

```text
FinSight-AI/
│
├── app.py
├── database.py
├── ml_category.py
├── expense_prediction.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── static/
    ├── finsight-logo.png
    ├── icon-192.png
    ├── icon-512.png
    └── manifest.json
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/selvax-20/my-first-project.git
```

### 2. Open the project folder

```bash
cd my-first-project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🤖 Machine Learning

FinSight AI uses text-based Machine Learning to predict expense categories from transaction descriptions.

The integrated categorization model uses:
- TF-IDF Vectorization
- Multinomial Naive Bayes

The current model is a prototype trained on a small, manually prepared dataset. Predictions may not always be accurate.

## 🗄️ Database

SQLite is used to store transaction details, including:
- Transaction ID
- Date
- Description
- Category
- Transaction type
- Amount

## 🔮 Future Improvements

- Monthly expense forecasting
- Improved ML model accuracy and evaluation
- Additional expense categories
- Advanced financial insights
- User authentication and personalized dashboards

## 👨‍💻 Project

**Project Name:** FinSight AI  
**Domain:** Artificial Intelligence and Data Science  
**Application Type:** Personal Finance Analyzer

---

*Built with Python, Machine Learning, and Streamlit.*