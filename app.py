import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="AI Network Traffic Classifier", layout="wide")

st.title("AI Network Traffic Classifier")

# Ensure model is created if not present
if not os.path.exists("model/model.pkl"):
    import train_model  

# Load model
model = joblib.load("model/model.pkl")

# File uploader 
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data")
    st.dataframe(df)

    try:
        # Convert protocol column
        df['protocol'] = df['protocol'].map({'TCP': 0, 'UDP': 1})

        X = df[['protocol', 'length', 'is_encrypted']]

        predictions = model.predict(X)

        df['Prediction'] = predictions
        df['Prediction'] = df['Prediction'].map({
            0: "Normal",
            1: "Suspicious"
        })

        st.subheader("Results")
        st.dataframe(df)

        st.subheader("Summary")
        st.bar_chart(df['Prediction'].value_counts())

    except Exception as e:
        st.error(f"Error processing file: {e}")