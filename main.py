from fastapi import FastAPI
import joblib
import numpy as np
import os

# -----------------------------
# Create FastAPI app (IMPORTANT)
# -----------------------------
app = FastAPI(title="Credit Card Fraud Detection API")

# -----------------------------
# Safe model path (fixes FileNotFoundError)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "fraud_xgboost.pkl")

# Load trained model
model = joblib.load(model_path)

# -----------------------------
# Root endpoint
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "🚀 Fraud Detection API is running",
        "status": "success"
    }

# -----------------------------
# Prediction endpoint
# -----------------------------
@app.post("/predict")
def predict(data: dict):

    try:
        # Convert input JSON → numpy array
        features = np.array(list(data.values())).reshape(1, -1)

        # Predict
        prediction = model.predict(features)[0]

        return {
            "fraud_prediction": int(prediction),
            "result": "🚨 FRAUD DETECTED" if prediction == 1 else "✅ SAFE TRANSACTION"
        }

    except Exception as e:
        return {
            "error": str(e),
            "message": "❌ Prediction failed. Check input format."
        }