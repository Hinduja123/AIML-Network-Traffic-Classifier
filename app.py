import streamlit as st
import joblib
import pandas as pd
from feature_extraction import extract_features

st.set_page_config(page_title="AI Network Traffic Classifier", layout="wide")

st.title("AI Network Traffic Classifier")

uploaded_file = st.file_uploader("Upload a PCAP file", type=["pcap"])

if uploaded_file:
    with open("temp.pcap", "wb") as f:
        f.write(uploaded_file.read())

    st.info("Processing packets...")

    # Load model
    model = joblib.load("model/model.pkl")

    # Extract features
    data = extract_features("temp.pcap")

    if data:
        df = pd.DataFrame(data, columns=['protocol', 'length', 'is_encrypted'])

        predictions = model.predict(df)

        df['Prediction'] = predictions
        df['Prediction'] = df['Prediction'].map({
            0: "Normal",
            1: "Suspicious"
        })

        st.success("Analysis Complete")

        # Show results
        st.subheader("Packet Analysis")
        st.dataframe(df)

        # Summary
        st.subheader("Summary")
        st.bar_chart(df['Prediction'].value_counts())

    else:
        st.error("No valid packets found.")