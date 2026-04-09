import pandas as pd


# ================================
# 📊 CORE ANALYSIS FUNCTIONS
# ================================

def monthly_sales_trend(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate monthly sales trend.
    """
    if 'order_date' not in df.columns or 'sales' not in df.columns:
        raise ValueError("Missing required columns")

    monthly = (
        df.groupby(df['order_date'].dt.to_period('M'))['sales']
        .sum()
        .reset_index()
    )

    monthly['order_date'] = monthly['order_date'].dt.to_timestamp()
    return monthly.sort_values('order_date')


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Top products by total sales.
    """
    return (
        df.groupby('product_name')['sales']
        .sum()
        .reset_index()
        .sort_values('sales', ascending=False)
        .head(n)
    )


def top_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    Top customers by total sales.
    """
    return (
        df.groupby('customer_name')['sales']
        .sum()
        .reset_index()
        .sort_values('sales', ascending=False)
        .head(n)
    )


def profit_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """
    Total profit by category.
    """
    return (
        df.groupby('category')['profit']
        .sum()
        .reset_index()
        .sort_values('profit', ascending=False)
    )


def region_performance(df: pd.DataFrame) -> pd.DataFrame:
    """
    Region-wise performance.
    """
    return (
        df.groupby('region')
        .agg({
            'sales': 'sum',
            'profit': 'sum',
            'quantity': 'sum'
        })
        .reset_index()
        .sort_values('sales', ascending=False)
    )


def loss_making_products(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify products with negative profit.
    """
    product_profit = (
        df.groupby('product_name')['profit']
        .sum()
        .reset_index()
    )

    return product_profit[product_profit['profit'] < 0].sort_values('profit')


# ================================
# 🔥 BUSINESS INSIGHTS FUNCTION
# ================================

def generate_insights(df: pd.DataFrame) -> None:
    """
    Generate meaningful business insights from dataset.
    """

    print("\n========== BUSINESS INSIGHTS ==========\n")

    # 🔹 1. Revenue concentration
    customer_sales = df.groupby('customer_name')['sales'].sum()
    total_revenue = customer_sales.sum()

    top_20_count = int(len(customer_sales) * 0.2)
    top_revenue = customer_sales.sort_values(ascending=False).head(top_20_count).sum()

    print("📊 Revenue Concentration:")
    print(f"Top 20% customers contribute ~{(top_revenue / total_revenue) * 100:.2f}% of revenue")
    print("➡️ Focus on retaining high-value customers and loyalty programs\n")

    # 🔹 2. Category insight
    category_df = profit_by_category(df)
    best_category = category_df.iloc[0]

    print("🏆 Category Performance:")
    print(f"{best_category['category']} is most profitable (${best_category['profit']:,.0f})")
    print("➡️ Invest more in this category for higher returns\n")

    # 🔹 3. Regional insight
    region_df = region_performance(df)
    worst_region = region_df.sort_values('profit').iloc[0]

    print("📉 Regional Performance:")
    print(f"{worst_region['region']} has lowest profit (${worst_region['profit']:,.0f})")
    print("➡️ Investigate pricing, logistics, or demand issues\n")

    # 🔹 4. Loss-making products
    loss_products = loss_making_products(df)

    print("⚠️ Product Profitability:")
    print(f"{len(loss_products)} products are loss-making")
    print("➡️ Consider removing or re-pricing these products\n")

    # 🔹 5. High sales but low profit
    risky_products = df.groupby('product_name').agg({
        'sales': 'sum',
        'profit': 'sum'
    }).reset_index()

    risky_products['profit_margin'] = risky_products['profit'] / risky_products['sales']
    risky_products = risky_products.sort_values('profit_margin').head(5)

    print("⚠️ High Sales but Low Profit Products:")
    for _, row in risky_products.iterrows():
        print(f"- {row['product_name']} → Profit Margin: {row['profit_margin']:.2%}")

    print("➡️ Optimize pricing or reduce cost for these products\n")

    print("======================================\n")


# ================================
# 🧾 SQL REFERENCES (INTERVIEW)
# ================================

"""
Monthly Sales:
SELECT DATE_TRUNC('month', order_date), SUM(sales)
FROM table GROUP BY 1;

Top Products:
SELECT product_name, SUM(sales)
FROM table GROUP BY product_name ORDER BY 2 DESC;

Loss Products:
SELECT product_name, SUM(profit)
FROM table GROUP BY product_name HAVING SUM(profit) < 0;
"""