# 📊 Interactive E-Commerce Sales Dashboard (Streamlit)

A live, interactive web dashboard built with **Streamlit + Plotly** to explore 5,000 e-commerce orders — with dynamic filters, KPI cards, and drill-down charts.

## ✨ Features
- **Sidebar filters**: city, category, and date range — every chart updates instantly
- **KPI cards**: total revenue, order count, average order value, unique customers
- **Interactive Plotly charts**: hover for exact values, zoom, pan
  - Monthly revenue trend line
  - Category revenue share (donut)
  - Top 10 products (horizontal bar)
  - Revenue by city
  - Orders by payment method
- **Live data table** of filtered orders

## 🛠️ Tech Stack
- **Streamlit** — web app framework
- **Plotly Express** — interactive visualizations
- **Pandas** — data manipulation
- `@st.cache_data` for performance

## ▶️ How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
The dashboard opens automatically in your browser at `http://localhost:8501`.

## 🌐 Live Demo
Deployable free on [Streamlit Community Cloud](https://streamlit.io/cloud) — connect this GitHub repo and it hosts the dashboard at a public URL.

## 📁 Project Structure
```
sales-dashboard/
├── data/
│   └── ecommerce_sales.csv   # 5,000-order transaction dataset
├── app.py                    # Streamlit dashboard app
├── requirements.txt
└── README.md
```

## 👤 Author
**Prashant Kumar Singh** — BCA, JIS University, Kolkata
Aspiring Data Analyst | Python • SQL • Excel
