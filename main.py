import os
import sys
import pandas as pd

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_loading import load_superstore_data
from data_cleaning import clean_data
from feature_engineering import engineer_features
from business_analysis import (
    monthly_sales_trend,
    top_products,
    top_customers,
    profit_by_category,
    region_performance,
    loss_making_products,
    generate_insights
)
from visualization import create_all_visualizations


def main():
    print("=== Sales Analytics Pipeline Started ===\n")

    raw_path = os.path.join('data', 'raw', 'Superstore.csv')
    processed_path = os.path.join('data', 'processed', 'superstore_cleaned.csv')

    try:
        # =========================
        # 1. LOAD DATA
        # =========================
        print("1. Loading data...")
        df = load_superstore_data(raw_path)
        print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns\n")

        # =========================
        # 📊 KPI SUMMARY (NEW 🔥)
        # =========================
        print("📊 KPI SUMMARY:")
        total_sales = df['sales'].sum()
        total_profit = df['profit'].sum()
        profit_margin = (total_profit / total_sales) * 100

        print(f"Total Sales: ${total_sales:,.0f}")
        print(f"Total Profit: ${total_profit:,.0f}")
        print(f"Profit Margin: {profit_margin:.2f}%\n")

        # =========================
        # 2. CLEAN DATA
        # =========================
        print("2. Cleaning data...")
        df = clean_data(df)

        # =========================
        # 3. FEATURE ENGINEERING
        # =========================
        print("3. Engineering features...")
        df = engineer_features(df)

        # =========================
        # 4. SAVE PROCESSED DATA
        # =========================
        print("4. Saving processed data...")
        os.makedirs(os.path.dirname(processed_path), exist_ok=True)
        df.to_csv(processed_path, index=False)
        print("Saved successfully\n")

        # =========================
        # 5. ANALYSIS
        # =========================
        print("5. Running analysis...\n")

        monthly = monthly_sales_trend(df)
        products = top_products(df, 10)
        customers = top_customers(df, 10)
        category = profit_by_category(df)
        region = region_performance(df)
        loss = loss_making_products(df)

        # =========================
        # 📊 DISPLAY RESULTS
        # =========================
        print("=== KEY INSIGHTS ===\n")

        print("📈 Recent Monthly Sales:")
        print(monthly.tail(5), "\n")

        print("🏆 Top 5 Products:")
        print(products.head(5), "\n")

        print("👥 Top 5 Customers:")
        print(customers.head(5), "\n")

        print("💰 Profit by Category:")
        print(category, "\n")

        print("🌍 Region Performance:")
        print(region, "\n")

        print(f"⚠️ Loss-making products count: {len(loss)}\n")

        # =========================
        # 🔥 BUSINESS INSIGHTS
        # =========================
        generate_insights(df)

        # =========================
        # 💾 SAVE OUTPUTS
        # =========================
        print("6. Saving outputs...")
        os.makedirs("outputs", exist_ok=True)

        monthly.to_csv("outputs/monthly_sales.csv", index=False)
        products.to_csv("outputs/top_products.csv", index=False)
        customers.to_csv("outputs/top_customers.csv", index=False)
        category.to_csv("outputs/profit_by_category.csv", index=False)
        region.to_csv("outputs/region_performance.csv", index=False)
        loss.to_csv("outputs/loss_products.csv", index=False)

        print("Outputs saved successfully\n")

        # =========================
        # 📊 VISUALIZATIONS
        # =========================
        print("7. Creating visualizations...")
        create_all_visualizations(df, {
            "monthly_sales": monthly,
            "top_products": products,
            "profit_by_category": category,
            "region_performance": region
        })

        print("\n=== PIPELINE COMPLETED SUCCESSFULLY ===")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()