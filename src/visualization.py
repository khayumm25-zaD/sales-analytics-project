import os
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set(style="whitegrid")


def create_all_visualizations(df, analysis_results):
    """
    Create and save all visualizations.
    """

    # Create folder
    os.makedirs("outputs/plots", exist_ok=True)

    # 1️⃣ Monthly Sales Trend
    monthly = analysis_results.get("monthly_sales")

    if monthly is not None:
        plt.figure(figsize=(10, 5))
        plt.plot(monthly['order_date'], monthly['sales'], marker='o')
        plt.title("Monthly Sales Trend")
        plt.xlabel("Month")
        plt.ylabel("Total Sales ($)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("outputs/plots/monthly_sales.png")
        plt.close()

    # 2️⃣ Top Products
    products = analysis_results.get("top_products")

    if products is not None:
        top5 = products.head(5)

        plt.figure(figsize=(10, 5))
        sns.barplot(data=top5, x='sales', y='product_name')
        plt.title("Top 5 Products by Sales")
        plt.xlabel("Sales")
        plt.ylabel("Product")
        plt.tight_layout()
        plt.savefig("outputs/plots/top_products.png")
        plt.close()

    # 3️⃣ Profit by Category
    category = analysis_results.get("profit_by_category")

    if category is not None:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=category, x='category', y='profit')
        plt.title("Profit by Category")
        plt.xlabel("Category")
        plt.ylabel("Profit")
        plt.tight_layout()
        plt.savefig("outputs/plots/profit_by_category.png")
        plt.close()

    # 4️⃣ Region Performance
    region = analysis_results.get("region_performance")

    if region is not None:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=region, x='region', y='sales')
        plt.title("Sales by Region")
        plt.xlabel("Region")
        plt.ylabel("Sales")
        plt.tight_layout()
        plt.savefig("outputs/plots/region_sales.png")
        plt.close()

    print("📊 Visualizations saved in 'outputs/plots/'")