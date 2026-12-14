import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Configuration ---
st.set_page_config(page_title="B2B Sales & Profitability Dashboard", page_icon="📊", layout="wide")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("data/b2b_sales_cleaned.csv")
    # Convert back to datetime for plotting
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df

df = load_data()

# --- Header ---
st.title("📊 B2B Sales & Profitability Dashboard")
st.markdown("""
**Welcome to the Executive Dashboard.** 
Use the sidebar filters to analyze sales performance, category margins, and customer value across the distributor's history. 
""")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

# 1. Date Range Filter
min_date = df["order_date"].min()
max_date = df["order_date"].max()
date_range = st.sidebar.date_input("Date Range", [min_date, max_date])

# 2. Category Filter
categories = ["All Categories"] + sorted(df["category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("Product Category", categories)

# --- Apply Filters ---
filtered_df = df.copy()

if len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered_df = filtered_df[(filtered_df["order_date"] >= start) & (filtered_df["order_date"] <= end)]

if selected_category != "All Categories":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]

# --- Top KPIs ---
st.subheader("1. Financial Pulse")
col1, col2, col3, col4 = st.columns(4)

total_rev = filtered_df["revenue"].sum()
total_cost = filtered_df["cost"].sum()
total_margin = filtered_df["margin"].sum()
margin_pct = (total_margin / total_rev * 100) if total_rev > 0 else 0
invoice_count = filtered_df["invoice_no"].nunique()
avg_order = total_rev / invoice_count if invoice_count > 0 else 0
late_ship_pct = (filtered_df["is_late"].sum() / len(filtered_df) * 100) if len(filtered_df) > 0 else 0

col1.metric("Total Revenue", f"KES {total_rev:,.0f}")
col2.metric("Total Margin", f"KES {total_margin:,.0f}", f"{margin_pct:.1f}% margin")
col3.metric("Total Orders", f"{invoice_count:,}")
col4.metric("Avg Order Value", f"KES {avg_order:,.0f}", f"{late_ship_pct:.1f}% late", delta_color="inverse")

st.markdown("---")

# --- Chart 1: Category Profitability ---
st.subheader("2. Category Performance")
col_a, col_b = st.columns(2)

with col_a:
    cat_margin = filtered_df.groupby("category")["margin"].sum().sort_values(ascending=False).reset_index()
    fig_cat = px.bar(cat_margin, x="margin", y="category", orientation="h", 
                     title="Total Margin by Category", 
                     color="margin", color_continuous_scale="Blues",
                     labels={"margin": "Margin (KES)", "category": "Category"})
    fig_cat.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_cat, use_container_width=True)

with col_b:
    cat_rev = filtered_df.groupby("category")["revenue"].sum().sort_values(ascending=False).reset_index()
    fig_rev = px.pie(cat_rev, values="revenue", names="category", title="Revenue Share by Category",
                     hole=0.4)
    st.plotly_chart(fig_rev, use_container_width=True)

# --- Chart 2: Top 10 Customers by Revenue ---
st.subheader("3. Top 10 Customers")
top_customers = filtered_df.groupby("customer").agg(
    revenue=("revenue", "sum"),
    margin=("margin", "sum"),
    orders=("invoice_no", "nunique")
).sort_values("revenue", ascending=False).head(10).reset_index()

fig_cust = px.bar(top_customers, x="customer", y="revenue", 
                  title="Top 10 Customers by Revenue",
                  text="revenue",
                  color="margin", color_continuous_scale="Viridis",
                  labels={"customer": "Customer", "revenue": "Revenue (KES)"})
fig_cust.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
st.plotly_chart(fig_cust, use_container_width=True)

# --- Chart 3: Monthly Revenue Trend ---
st.subheader("4. Monthly Revenue & Margin Trend")
monthly = filtered_df.groupby("year_month").agg(
    revenue=("revenue", "sum"),
    margin=("margin", "sum")
).reset_index()

fig_trend = px.line(monthly, x="year_month", y=["revenue", "margin"], markers=True,
                    title="Monthly Revenue vs Margin",
                    labels={"value": "Amount (KES)", "year_month": "Month", "variable": "Metric"})
st.plotly_chart(fig_trend, use_container_width=True)

# --- Data Expander ---
with st.expander("View Filtered Raw Data"):
    st.dataframe(filtered_df)