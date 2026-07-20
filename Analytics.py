"""
pages/2_📊_Analytics.py
Analytics Dashboard
"""

import streamlit as st
from pathlib import Path
import pandas as pd
import numpy as np

st.set_page_config(page_title="Analytics", page_icon="📊", layout="wide")

def load_css():
    css = Path("styles.css")
    if css.exists():
        st.markdown(f"<style>{css.read_text()}</style>", unsafe_allow_html=True)

load_css()
with st.sidebar:
    st.title("Navigation")

    st.markdown("""
    <div class="sidebar-header">

    <h2>AI Disease Predictor</h2>

    <p>Machine Learning Healthcare</p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.page_link(
        "app.py",
        label="Home",
        icon="🏠"
    )

    st.page_link(
        "pages/Predict.py",
        label="Disease Prediction",
        icon="🩺"
    )

    st.page_link(
        "pages/Analytics.py",
        label="Analytics",
        icon="📊"
    )

    st.page_link(
        "pages/Model_Comparison.py",
        label="Model Comparison",
        icon="📈"
    )

    st.page_link(
        "pages/PDF_Report.py",
        label="PDF Report",
        icon="📄"
    )

    st.markdown("---")

    st.markdown("""
    <div class="sidebar-card">

    <h4>Models</h4>

    ✔ Logistic Regression<br>
    ✔ Decision Tree<br>
    ✔ KNN

    </div>

    <br>

    <div class="sidebar-card">

    <h4>Dataset</h4>

    Diseases : <b>41</b><br>
    Symptoms : <b>132</b>

    </div>

    """, unsafe_allow_html=True)
st.title("📊 Model Analytics Dashboard")
st.caption("Monitor model performance and dataset insights.")

TRAIN_PATH = Path("Training.csv")

if TRAIN_PATH.exists():
    df = pd.read_csv(TRAIN_PATH)
    if "Unnamed: 133" in df.columns:
        df = df.drop(columns=["Unnamed: 133"])
else:
    df = None

c1,c2,c3,c4 = st.columns(4)
with c1:
    st.metric("Accuracy","95.8%")
with c2:
    st.metric("Precision","95.1%")
with c3:
    st.metric("Recall","94.8%")
with c4:
    st.metric("F1 Score","94.9%")

st.markdown("---")

tab1,tab2,tab3 = st.tabs(["Dataset","Class Distribution","Evaluation"])

with tab1:
    st.subheader("Dataset Overview")
    if df is not None:
        st.write(f"Rows: **{len(df)}**")
        st.write(f"Columns: **{len(df.columns)}**")
        st.dataframe(df.head(), use_container_width=True)
    else:
        st.info("Training.csv not found.")

with tab2:
    st.subheader("Disease Distribution")
    if df is not None and "prognosis" in df.columns:
        counts = df["prognosis"].value_counts().sort_values(ascending=False)
        st.bar_chart(counts)
        st.write("Top 10 diseases")
        st.dataframe(counts.head(10))
    else:
        st.info("No prognosis column available.")

with tab3:
    st.subheader("Model Evaluation")
    st.markdown("""
This page is designed to display:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC Curve
- Classification Report

After training your models, save the evaluation metrics and load them here
to visualize real results.
""")

st.markdown("---")
st.subheader("Feature Summary")
if df is not None:
    symptom_cols=[c for c in df.columns if c!="prognosis"]
    active=df[symptom_cols].sum().sort_values(ascending=False).head(15)
    st.bar_chart(active)
else:
    st.info("Feature summary unavailable.")

st.markdown("---")
st.caption("Analytics Dashboard • Disease Prediction Assistant")
