import streamlit as st
import pandas as pd
import os

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Invoice Fraud Detection",
    page_icon="💳",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main{
    background-color:#F5F7FA;
}

.block-container{
    padding-top:2rem;
}

h1{
    color:#0E4C92;
}

div[data-testid="metric-container"]{
    background:white;
    border-radius:12px;
    padding:15px;
    box-shadow:0px 0px 10px rgba(0,0,0,0.10);
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# TITLE
# =====================================================

st.title("💳 AI Invoice Fraud Detection Dashboard")

st.markdown(
"""
Professional End-to-End Data Science Project
"""
)

# =====================================================
# LOAD DATA
# =====================================================

DATA_PATH = "data/processed/features.csv"

if not os.path.exists(DATA_PATH):

    st.error("features.csv not found")

    st.stop()

df = pd.read_csv(DATA_PATH)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.image(
    "https://img.icons8.com/color/96/artificial-intelligence.png",
    width=80
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Dataset",
        "Prediction",
        "About"
    ]
)

st.sidebar.markdown("---")

# =====================================================
# FILTERS
# =====================================================

if "Department" in df.columns:

    department = st.sidebar.multiselect(

        "Department",

        options=sorted(df["Department"].unique()),

        default=sorted(df["Department"].unique())

    )

    df = df[df["Department"].isin(department)]

if "Country" in df.columns:

    country = st.sidebar.multiselect(

        "Country",

        options=sorted(df["Country"].unique()),

        default=sorted(df["Country"].unique())

    )

    df = df[df["Country"].isin(country)]

# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.header("Business KPI Dashboard")

    total_invoice = len(df)

    total_amount = round(
        df["Invoice_Amount"].sum(),
        2
    )

    fraud_cases = int(df["Fraud"].sum())

    fraud_percentage = round(
        fraud_cases / total_invoice * 100,
        2
    )

    average_invoice = round(
        df["Invoice_Amount"].mean(),
        2
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Invoices",
        f"{total_invoice:,}"
    )

    col2.metric(
        "Fraud Cases",
        fraud_cases
    )

    col3.metric(
        "Fraud %",
        f"{fraud_percentage}%"
    )

    col4.metric(
        "Average Invoice",
        f"₹ {average_invoice:,.0f}"
    )

    st.markdown("---")

    col5, col6 = st.columns(2)

    with col5:

        st.subheader("Dataset Preview")

        st.dataframe(df.head(10))

    with col6:

        st.subheader("Summary Statistics")

        st.dataframe(
            df.describe()
        )

# =====================================================
# DATASET
# =====================================================

elif page == "Dataset":

    st.header("Complete Dataset")

    st.dataframe(df)

# =====================================================
# PREDICTION
# =====================================================

elif page == "Prediction":

    st.header("Prediction Module")

    st.info(
        "Prediction page will be added in Part 3."
    )

# =====================================================
# ABOUT
# =====================================================

else:

    st.header("About Project")

    st.markdown("""

### AI Invoice Fraud Detection

Technology Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- SQLite
- Streamlit

Features

- Invoice Matching
- Fraud Detection
- Machine Learning
- Dashboard
- Database
- Data Analytics

Author

Aman Kumar

    """)
import plotly.express as px
import plotly.graph_objects as go
st.markdown("---")
st.subheader("📊 Fraud Distribution")

fraud_chart = px.pie(
    df,
    names="Fraud",
    title="Fraud vs Non-Fraud",
    hole=0.5
)

st.plotly_chart(fraud_chart, use_container_width=True)
dept = df.groupby("Department")["Invoice_Amount"].sum().reset_index()

dept_chart = px.bar(
    dept,
    x="Department",
    y="Invoice_Amount",
    title="Department-wise Invoice Amount"
)

st.plotly_chart(dept_chart, use_container_width=True)
temp = df.copy()

temp["Invoice_Date"] = pd.to_datetime(temp["Invoice_Date"])

monthly = (
    temp.groupby(
        temp["Invoice_Date"].dt.to_period("M")
    )["Invoice_Amount"]
    .sum()
    .reset_index()
)

monthly["Invoice_Date"] = monthly["Invoice_Date"].astype(str)

trend = px.line(
    monthly,
    x="Invoice_Date",
    y="Invoice_Amount",
    markers=True,
    title="Monthly Invoice Trend"
)

st.plotly_chart(trend, use_container_width=True)
corr = df.select_dtypes(include="number").corr()

heatmap = px.imshow(
    corr,
    text_auto=True,
    title="Correlation Heatmap"
)

st.plotly_chart(heatmap, use_container_width=True)

import joblib
import numpy as np
# ============================
# Load ML Model
# ============================

MODEL_PATH = "models/best_model.pkl"

model = None

if os.path.exists(MODEL_PATH):

    model = joblib.load(MODEL_PATH)

elif page == "Prediction":

    st.header(" Invoice Fraud Prediction")

    if model is None:

        st.error("Model not found.")

    else:

        uploaded_file = st.file_uploader(
            "Upload CSV File",
            type=["csv"]
        )

        if uploaded_file is not None:

            test_df = pd.read_csv(uploaded_file)

            st.subheader("Uploaded Dataset")

            st.dataframe(test_df.head())

            if st.button("Predict Fraud"):

                X = test_df.copy()

                if "Fraud" in X.columns:
                    X = X.drop(columns=["Fraud"])

                try:

                    prediction = model.predict(X)

                    probability = model.predict_proba(X)[:,1]

                    result = test_df.copy()

                    result["Prediction"] = prediction

                    result["Fraud Probability"] = probability.round(3)

                    st.success("Prediction Completed")

                    st.dataframe(result)

                    fraud_cases = int(result["Prediction"].sum())

                    col1,col2,col3 = st.columns(3)

                    col1.metric(
                        "Invoices",
                        len(result)
                    )

                    col2.metric(
                        "Fraud Cases",
                        fraud_cases
                    )

                    col3.metric(
                        "Fraud %",
                        f"{fraud_cases/len(result)*100:.2f}%"
                    )

                    csv = result.to_csv(index=False)

                    st.download_button(
                        "Download Result",
                        csv,
                        "prediction.csv",
                        "text/csv"
                    )

                except Exception as e:

                    st.error(e)
else:

    st.warning("Model file not found. Prediction page disabled.")

    st.markdown("""
<style>

body{
    background:#F4F6F9;
}

.main{
    background:#F4F6F9;
}

.block-container{
    padding-top:1rem;
}

div[data-testid="metric-container"]{
    background:white;
    border-radius:15px;
    padding:20px;
    border-left:8px solid #0E76FD;
    box-shadow:0px 4px 12px rgba(0,0,0,0.15);
}

h1{
    color:#0E76FD;
    font-weight:bold;
}

h2,h3{
    color:#202124;
}

.stButton>button{

    background:#0E76FD;

    color:white;

    border-radius:8px;

    border:none;

    font-weight:bold;

    width:100%;
}

.stButton>button:hover{

    background:#084EB5;

    color:white;

}

</style>
""", unsafe_allow_html=True)
col1,col2 = st.columns([1,6])

with col1:

    st.image(
        "https://img.icons8.com/color/96/artificial-intelligence.png",
        width=80
    )
with col2:

    st.title("AI Invoice Fraud Detection")

    st.caption(
        "Professional Data Science Dashboard"
    )
    st.markdown("---")

st.subheader("📌 Business Insights")

high_value = len(
    df[df["Invoice_Amount"]>200000]
)

high_risk = len(
    df[df["Fraud"]==1]
)

col1,col2=st.columns(2)

with col1:

    st.success(
        f"High Value Invoices : {high_value}"
    )

with col2:

    st.error(
        f"Fraudulent Invoices : {high_risk}"
    )
    st.markdown("---")

st.subheader("🏢 Top Risk Vendors")

vendor = (

    df[df["Fraud"]==1]

    .groupby("Vendor_Name")

    .size()

    .sort_values(ascending=False)

    .head(10)

)

st.bar_chart(vendor)
st.subheader("Department Analysis")

dept = (

    df.groupby("Department")

    ["Invoice_Amount"]

    .sum()

)

st.bar_chart(dept)
csv=df.to_csv(index=False)

st.download_button(

    "Download Dashboard Dataset",

    csv,

    "dashboard.csv",

    "text/csv"

)