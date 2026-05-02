import streamlit as st
import requests

st.set_page_config(page_title="Fraud Detection System", layout="centered")

st.title("💳 Credit Card Fraud Detection System")
st.write("Enter transaction details to check fraud risk")

# -----------------------
# INPUTS (simplified UI)
# -----------------------

time = st.number_input("Time", value=0.0)
amount = st.number_input("Amount", value=100.0)

# For simplicity, we use dummy values for V1–V28
st.subheader("Advanced Features (V1–V28)")
v_values = []

for i in range(1, 29):
    val = st.number_input(f"V{i}", value=0.0)
    v_values.append(val)

# -----------------------
# PREDICT BUTTON
# -----------------------

if st.button("Check Fraud 🚨"):

    data = {
        "Time": time,
        "Amount": amount
    }

    # add V1–V28
    for i in range(28):
        data[f"V{i+1}"] = v_values[i]

    # call FastAPI
    response = requests.post("http://127.0.0.1:8000/predict", json=data)

    result = response.json()

    if result["fraud_prediction"] == 1:
        st.error("🚨 FRAUD DETECTED")
    else:
        st.success("✅ SAFE TRANSACTION")

    st.json(result)