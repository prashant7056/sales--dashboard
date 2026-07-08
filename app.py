"""
Interactive Sales Dashboard
---------------------------
A Streamlit web app to explore 5,000 e-commerce orders with
filters, KPIs and interactive charts.

Run with:  streamlit run app.py
Author: Prashant Kumar Singh
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")


# ----------------------------------------------------------
# Load data (cached so it only loads once)
# ----------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/ecommerce_sales.csv", parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


df = load_data()

# ----------------------------------------------------------
# Sidebar filters
# ----------------------------------------------------------
st.sidebar.header("🔍 Filters")

cities = st.sidebar.multiselect(
    "City", options=sorted(df["city"].unique()), default=[]
)
categories = st.sidebar.multiselect(
    "Category", options=sorted(df["category"].unique()), default=[]
)
date_range = st.sidebar.date_input(
    "Date range",
    value=(df["order_date"].min().date(), df["order_date"].max().date()),
)

# Apply filters
filtered = df.copy()
if cities:
    filtered = filtered[filtered["city"].isin(cities)]
if categories:
    filtered = filtered[filtered["category"].isin(categories)]
if len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered["order_date"] >= start) & (filtered["order_date"] <= end)]

# ----------------------------------------------------------
# Header + KPI cards
# ----------------------------------------------------------
st.title("📊 E-Commerce Sales Dashboard")
st.caption("Interactive analysis of 5,000 orders (2024–2025) — filter by city, category and date.")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"₹{filtered['revenue'].sum():,.0f}")
col2.metric("Orders", f"{filtered['order_id'].nunique():,}")
aov = filtered["revenue"].sum() / max(filtered["order_id"].nunique(), 1)
col3.metric("Avg Order Value", f"₹{aov:,.0f}")
col4.metric("Unique Customers", f"{filtered['customer_id'].nunique():,}")

st.divider()

# ----------------------------------------------------------
# Row 1: revenue trend + category share
# ----------------------------------------------------------
left, right = st.columns([2, 1])

with left:
    monthly = filtered.groupby("month", as_index=False)["revenue"].sum()
    fig = px.line(monthly, x="month", y="revenue", markers=True,
                  title="Monthly Revenue Trend")
    fig.update_layout(xaxis_title="", yaxis_title="Revenue (₹)")
    st.plotly_chart(fig, use_container_width=True)

with right:
    cat = filtered.groupby("category", as_index=False)["revenue"].sum()
    fig = px.pie(cat, names="category", values="revenue", hole=0.45,
                 title="Revenue Share by Category")
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# Row 2: top products + city performance
# ----------------------------------------------------------
left2, right2 = st.columns(2)

with left2:
    top_prod = (filtered.groupby("product", as_index=False)["revenue"]
                .sum().nlargest(10, "revenue"))
    fig = px.bar(top_prod.sort_values("revenue"), x="revenue", y="product",
                 orientation="h", title="Top 10 Products by Revenue")
    fig.update_layout(xaxis_title="Revenue (₹)", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with right2:
    city_rev = (filtered.groupby("city", as_index=False)["revenue"]
                .sum().sort_values("revenue", ascending=False))
    fig = px.bar(city_rev, x="city", y="revenue", title="Revenue by City")
    fig.update_layout(xaxis_title="", yaxis_title="Revenue (₹)")
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------
# Row 3: payment methods + raw data
# ----------------------------------------------------------
left3, right3 = st.columns([1, 2])

with left3:
    pay = filtered["payment_method"].value_counts().reset_index()
    pay.columns = ["payment_method", "orders"]
    fig = px.bar(pay, x="orders", y="payment_method", orientation="h",
                 title="Orders by Payment Method")
    fig.update_layout(xaxis_title="Orders", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with right3:
    st.subheader("📋 Order Data")
    st.dataframe(
        filtered.sort_values("order_date", ascending=False).head(200),
        use_container_width=True, height=340,
    )

st.caption("Built with Streamlit + Plotly | Data: synthetic e-commerce transactions")
