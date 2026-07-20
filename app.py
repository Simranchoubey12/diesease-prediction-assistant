import streamlit as st
from pathlib import Path

# ======================================================
# PAGE CONFIGURATION
# ======================================================

st.set_page_config(
    page_title="AI Disease Prediction System",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="locked"
)

# ======================================================
# LOAD CSS
# ======================================================

css = Path("styles.css")

if css.exists():
    st.markdown(
        f"<style>{css.read_text()}</style>",
        unsafe_allow_html=True
    )
# ======================================================
# SIDEBAR
# ======================================================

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
# Hide Streamlit default menu/footer
st.markdown("""
<style>
#MainMenu{visibility:hidden;}
footer{visibility:hidden;}

</style>
""", unsafe_allow_html=True)

# ======================================================
# MAIN HTML
# ======================================================

st.markdown("""

<div class="page">

<!-- ================= NAVBAR ================= -->

<div class="navbar">

<div class="logo">
🩺 AI <span>Disease Predictor</span>
</div>

<div class="nav-links">
<a href="#home">Home</a>
<a href="#features">Features</a>
<a href="#about">About</a>
</div>

</div> """,unsafe_allow_html=True)

# ======================================================
# HERO
# ======================================================

left, right = st.columns([1.2, 1], vertical_alignment="center")

with left:

    st.markdown("""
    <div class="hero-streamlit">

    <h1 class="hero-title">

    Predict Diseases using
    <span>Machine Learning</span>

    </h1>

    <p class="hero-text">

    Our AI-powered Disease Prediction System helps identify
    possible diseases based on the symptoms selected by the user.

    The system compares multiple Machine Learning models and
    provides detailed disease information, precautions,
    recommended diet, medicines and downloadable reports.

    </p>

    </div>

    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        st.page_link(
            "pages/Predict.py",
            label="Start Prediction",
            use_container_width=True
        )

    with c2:

        st.page_link(
            "pages/Analytics.py",
            label="View Analytics",
            use_container_width=True
        )

with right:

    st.image(
        "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=900",
        use_container_width=True
    )

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""<!-- ================= FEATURES ================= -->

<div id="features">

<h2 class="section-title">

Powerful Features

</h2>

<p class="section-subtitle">

Everything you need for intelligent disease prediction.

</p>

<div class="features">

<div class="feature-card fade-up">

<div class="feature-icon">

🩺

</div>

<h3 class="feature-title">

Disease Prediction

</h3>

<p class="feature-text">

Predict diseases instantly using
Machine Learning algorithms trained
on symptom datasets.

</p>

</div>

<div class="feature-card fade-up">

<div class="feature-icon">

🤖

</div>

<h3 class="feature-title">

Multiple ML Models

</h3>

<p class="feature-text">

Compare Logistic Regression,
KNN and Decision Tree
performance.

</p>

</div>

<div class="feature-card fade-up">

<div class="feature-icon">

📊

</div>

<h3 class="feature-title">

Analytics Dashboard

</h3>

<p class="feature-text">

Visualize disease trends,
model performance and
dataset insights.

</p>

</div>

<div class="feature-card fade-up">

<div class="feature-icon">

📄

</div>

<h3 class="feature-title">

Medical Report

</h3>

<p class="feature-text">

Generate downloadable PDF
reports containing prediction
results and recommendations.

</p>

</div>

</div>

</div>
<!-- ================= STATISTICS ================= -->

<div class="analytics-container">

<h2 class="section-title">

Why Choose Our System?

</h2>

<p class="section-subtitle">

Fast, intelligent and reliable disease prediction.

</p>

<div class="analytics-grid">

<div class="analytics-card hover-scale">

<div class="analytics-icon">

🦠

</div>

<div class="analytics-number">

41

</div>

<div class="analytics-title">

Diseases Covered

</div>

</div>

<div class="analytics-card hover-scale">

<div class="analytics-icon">

🤖

</div>

<div class="analytics-number">

3

</div>

<div class="analytics-title">

Machine Learning Models

</div>

</div>

<div class="analytics-card hover-scale">

<div class="analytics-icon">

💡

</div>

<div class="analytics-number">

132

</div>

<div class="analytics-title">

Symptoms Supported

</div>

</div>

<div class="analytics-card hover-scale">

<div class="analytics-icon">

📄

</div>

<div class="analytics-number">

100%

</div>

<div class="analytics-title">

PDF Report Generation

</div>

</div>

</div>

</div>



<!-- ================= ABOUT ================= -->

<div id="about" class="glass-card">

<h2 class="section-title">

About This Project

</h2>

<p class="hero-text">

This AI Disease Prediction System is developed using Machine Learning
to assist users in identifying possible diseases based on the symptoms
they experience.

The application compares multiple Machine Learning models including
Logistic Regression, K-Nearest Neighbors (KNN), and Decision Tree
to provide predictions.

Users also receive detailed disease information, recommended
precautions, diet suggestions, recovery tips, specialist recommendations,
and downloadable PDF reports.

</p>

</div>



<!-- ================= CALL TO ACTION ================= -->

<div class="result-card" style="margin-top:60px;">

<h2 class="result-title">

Ready to Check Your Symptoms?

</h2>

<h1 class="result-disease">

Start Your Prediction

</h1>

<p class="result-sub">

Select your symptoms and let our Machine Learning model assist
you with a possible prediction.

</p>

<br>

<a class="btn-primary">

🩺 Predict Disease

</a>

</div>



<!-- ================= FOOTER ================= -->

<div class="footer">

<h3>

AI Disease Prediction System

</h3>

<p>

Built using Streamlit, Python, Scikit-learn and Machine Learning.

</p>

<br>

<p>

© 2026 All Rights Reserved

</p>

</div>



</div>
""", unsafe_allow_html=True)

