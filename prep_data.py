import pandas as pd
import numpy as np

def prep_b2b_data(filepath):
    # 1. Load and clean columns
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip().str.lower()
    
    # 2. Parse Dates
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="mixed")
    
    # 3. Clean Text columns
    df["category"] = df["category"].str.strip().str.lower()
    
    # 4. Recalculate and verify economic columns
    # Ensure revenue, cost, margin are consistent
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["cost"] = df["quantity"] * df["unit_cost"]
    df["margin"] = df["revenue"] - df["cost"]
    df["margin_pct"] = (df["margin"] / df["revenue"]) * 100
    
    # 5. Create Time Dimensions
    df["year_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["ship_delay_days"] = (df["ship_date"] - df["order_date"]).dt.days
    
    # 6. Flag Late Ships
    df["is_late"] = df["ship_delay_days"] > 1
    
    print(f"✅ Data prepped: {len(df)} rows, {df['customer_id'].nunique()} customers.")
    print("Columns:", list(df.columns))
    
    # Save cleaned data for the dashboard
    df.to_csv("data/b2b_sales_cleaned.csv", index=False)
    return df

if __name__ == "__main__":
    prep_b2b_data("data/b2b_sales_raw.csv")