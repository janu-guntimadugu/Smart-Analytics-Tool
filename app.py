import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

st.title("📊 Smart Analytics Tool")

file = st.file_uploader("Upload CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.subheader("📌 Preview")
    st.dataframe(df.head())

    st.subheader("❌ Missing Values")
    st.write(df.isnull().sum())

    st.subheader("📊 Statistics")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include=np.number).columns

    if len(numeric_cols) > 0:

        st.subheader("📈 Line Chart")
        st.plotly_chart(px.line(df, y=numeric_cols[0]))

        st.subheader("📊 Bar Chart")
        st.plotly_chart(px.bar(df, y=numeric_cols[0]))

        st.subheader("📉 Histogram")
        st.plotly_chart(px.histogram(df, x=numeric_cols[0]))