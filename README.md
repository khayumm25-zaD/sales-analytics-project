# Sales Analytics Project

A comprehensive data analytics project that processes and analyzes Superstore sales data to extract valuable business insights. This project demonstrates end-to-end data engineering and analysis skills, from data loading and cleaning to feature engineering, business analysis, and visualization.

## 🚀 Features

- **Data Loading**: Robust CSV loading with error handling
- **Data Cleaning**: Standardization, missing value handling, date conversion, and deduplication
- **Feature Engineering**: Date features, profit margins, and processing time calculations
- **Business Analysis**: Multiple analytical functions for sales trends, top performers, and profitability
- **Visualization**: Clean, professional charts using Matplotlib and Seaborn
- **SQL Equivalents**: All analyses include corresponding SQL query examples

## 🛠 Tech Stack

- **Python 3.x**
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical operations
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical data visualization

## 📁 Project Structure

```
sales-analytics/
├── data/
│   ├── raw/
│   │   └── Superstore.csv          # Raw dataset
│   └── processed/
│       └── superstore_cleaned.csv  # Cleaned and processed data
├── src/
│   ├── data_loading.py             # Data loading functions
│   ├── data_cleaning.py            # Data cleaning pipeline
│   ├── feature_engineering.py      # Feature creation
│   ├── business_analysis.py        # Business analytics functions
│   └── visualization.py            # Chart creation functions
├── main.py                         # Main pipeline execution
├── requirements.txt                 # Python dependencies
└── README.md                       # Project documentation
```

## 📊 Key Insights

Based on the Superstore dataset analysis, this project provides insights into:

- **Sales Trends**: Monthly sales patterns and growth trends
- **Top Performers**: Best-selling products and highest-value customers
- **Profitability Analysis**: Profit margins by category and region
- **Regional Performance**: Sales, profit, and quantity metrics across regions
- **Loss Analysis**: Identification of products with negative profit margins

## 🏃 How to Run

### Prerequisites

- Python 3.7+
- pip package manager

### Installation

1. Clone or download the project
2. Navigate to the project directory
3. Install dependencies:

```bash
pip install -r requirements.txt
```

### Execution

Run the complete analytics pipeline:

```bash
python main.py
```

The pipeline will:
1. Load the raw Superstore.csv data
2. Clean and preprocess the data
3. Engineer additional features
4. Perform business analysis
5. Generate visualizations
6. Display key insights in the console

### Output

- Processed data saved to `data/processed/superstore_cleaned.csv`
- Console output with key business metrics
- Visual charts displayed (and optionally saved)

## 🔍 Analysis Functions

The project includes the following analytical capabilities:

- `monthly_sales_trend()` - Time-series sales analysis
- `top_products()` - Product performance ranking
- `top_customers()` - Customer value analysis
- `profit_by_category()` - Category profitability
- `region_performance()` - Regional business metrics
- `loss_making_products()` - Loss identification

Each function includes equivalent SQL queries for database implementation.

## 📈 Sample Visualizations

The project generates clean, professional visualizations including:
- Monthly sales trend line charts
- Top products horizontal bar charts
- Profit by category bar charts
- Multi-metric region performance dashboards

## 🤝 Contributing

This is a portfolio project demonstrating data analytics skills. For educational purposes, feel free to:
- Fork and modify the code
- Add new analysis functions
- Enhance visualizations
- Optimize performance

## 📄 License

This project is for educational and portfolio purposes. The Superstore dataset is commonly used for learning and demonstration.

---

**Note**: Ensure the Superstore.csv file is placed in the `data/raw/` directory before running the pipeline.