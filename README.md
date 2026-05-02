📌 Credit Card Fraud Detection System
🧠 Overview

The Credit Card Fraud Detection System is an end-to-end Machine Learning project designed to detect fraudulent credit card transactions in near real-time. It uses advanced classification algorithms and handles highly imbalanced datasets using techniques like SMOTE. The system is deployed using FastAPI for backend prediction and Streamlit for an interactive user dashboard.

🎯 Problem Statement

Credit card fraud is one of the biggest challenges in the financial industry. Fraudulent transactions are extremely rare compared to normal transactions, making detection difficult. This project aims to build a robust ML system that can accurately identify fraudulent transactions and reduce financial losses.

🚀 Features
Real-time fraud prediction API using FastAPI
Interactive Streamlit dashboard
Handles imbalanced dataset using SMOTE
High-performance ML model (XGBoost / Random Forest)
Precision, Recall, Confusion Matrix evaluation
Clean modular project structure
🛠️ Tech Stack
Programming Language: Python
Libraries: Pandas, NumPy, Scikit-learn, Imbalanced-learn
ML Models: XGBoost / Random Forest / Logistic Regression
Backend: FastAPI
Frontend: Streamlit
Visualization: Matplotlib, Seaborn
📊 Dataset
Source: Kaggle
Dataset: Credit Card Fraud Detection Dataset (European transactions)
Link: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

Features:

Time
Amount
V1–V28 (PCA transformed features)
Class (0 = Normal, 1 = Fraud)
🏗️ Project Architecture
Transaction Data
      ↓
Data Preprocessing
      ↓
Feature Scaling + SMOTE
      ↓
ML Model Training (XGBoost)
      ↓
Model Evaluation
      ↓
FastAPI Prediction API
      ↓
Streamlit Dashboard
      ↓
Fraud Alert Output
📂 Project Structure
Credit-Fraud-System/
│
├── app/                 # FastAPI backend
├── data/               # Dataset (not uploaded to GitHub)
├── models/             # Trained ML models
├── notebooks/          # Jupyter notebooks
├── dashboard.py        # Streamlit UI
├── requirements.txt    # Dependencies
├── .gitignore
└── README.md
⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/gauri982/credit-card-fraud-detection-system.git
cd credit-card-fraud-detection-system
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Run Project
🔹 Start FastAPI Server
uvicorn app.main:app --reload
🔹 Run Streamlit Dashboard
streamlit run dashboard.py
📈 Model Performance
Accuracy: ~99% (imbalanced dataset)
Precision: High fraud detection accuracy
Recall: Optimized to detect rare fraud cases
Technique: SMOTE + XGBoost
📸 Screenshots (Add Later)
Dashboard UI
Fraud prediction output
Confusion matrix
API response
💡 Key Learnings
Handling imbalanced datasets
Real-time ML deployment
API integration with ML models
End-to-end system design
Feature engineering for fraud detection
👨‍💻 Author

gauri k
Computer Engineering Student (SPPU)
