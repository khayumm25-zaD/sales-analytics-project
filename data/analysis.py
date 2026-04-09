import pandas as pd
import numpy as np

# Step 1: Load and Inspect the Dataset
# ====================================

# Load the Superstore dataset
# Note: We're parsing dates automatically for 'Order Date' and 'Ship Date' columns
# Using latin1 encoding as the dataset may contain special characters
try:
    df = pd.read_csv('Superstore.csv', parse_dates=['Order Date', 'Ship Date'], encoding='latin1')
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: Superstore.csv not found. Please ensure the file is in the same directory.")
    exit()
except Exception as e:
    print(f"Error loading dataset: {e}")
    exit()

# Basic inspection
print("\n" + "="*50)
print("DATASET INSPECTION")
print("="*50)

# Dataset shape
print(f"\nDataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")

# Column names and data types
print("\nColumn Names and Data Types:")
print(df.dtypes)

# First 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Summary statistics for numerical columns
print("\nSummary Statistics for Numerical Columns:")
print(df.describe())

# Check for missing values
print("\nMissing Values per Column:")
missing_values = df.isnull().sum()
print(missing_values)

# Check for duplicates
duplicate_count = df.duplicated().sum()
print(f"\nNumber of Duplicate Rows: {duplicate_count}")

# Unique values in categorical columns
categorical_cols = ['Ship Mode', 'Segment', 'Country', 'Region', 'Category', 'Sub-Category']
print("\nUnique Values in Categorical Columns:")
for col in categorical_cols:
    if col in df.columns:
        unique_count = df[col].nunique()
        print(f"{col}: {unique_count} unique values")

# Date range
if 'Order Date' in df.columns:
    print(f"\nOrder Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")

print("\n" + "="*50)
print("INSPECTION COMPLETE")
print("="*50)