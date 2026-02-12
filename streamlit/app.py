import os
import streamlit as st
import pandas as pd

st.title("🚕 Ola Ride Insights Dashboard")
st.write("Streamlit app is working!")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "ola_cleaned.csv")

df = pd.read_csv(DATA_PATH)

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Booking Status Distribution")
st.bar_chart(df["Booking_Status"].value_counts())

st.subheader("Vehicle Type Distribution")
st.bar_chart(df["Vehicle_Type"].value_counts())

st.subheader("Payment Method Distribution")
st.bar_chart(df["Payment_Method"].value_counts())
