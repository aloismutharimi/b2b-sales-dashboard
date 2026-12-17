# B2B Sales & Profitability Dashboard

An end-to-end data analysis project and interactive Streamlit dashboard for a Kenyan B2B wholesale distributor. This tool transforms 5,000 raw invoice lines into an executive-level business intelligence tool.

## 🔗 Live Demo
👉 **[View the Live Dashboard](https://your-app-link-here.streamlit.app)** *(Replace after deployment)*

## 📊 Key Business Insights (From the Data)
- **Financial Pulse:** Total revenue is **KES 2.72M** with a healthy **28.5% profit margin**.
- **Margin Drivers:** **Cleaning supplies** generate the highest total margin, while **Copy paper** accounts for the largest share of total revenue (30.7%).
- **Operational Red Flag:** **44.3% of shipments are late** (taking more than 1 business day to fulfill). Fixing fulfillment speed is the #1 operational opportunity.
- **Customer Concentration:** The Top 10 customers drive a massive portion of total revenue, requiring dedicated account management.

## 🛠️ How to Run Locally
1. Install dependencies:
   ```bash
   python -m pip install streamlit pandas plotly
   ```
2. Clean and prep the data (if starting from raw):
    ```bash
    python prep_data.py
    ```
3. Launch the dashboard:
    ```bash
    python -m streamlit run app.py
    ```