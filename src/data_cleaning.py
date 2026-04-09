import pandas as pd
from typing import List

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names to lowercase with underscores.

    Args:
        df (pd.DataFrame): Input DataFrame

    Returns:
        pd.DataFrame: DataFrame with cleaned column names
    """
    df = df.copy()
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('-', '_')
    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values logically.

    Args:
        df (pd.DataFrame): Input DataFrame

    Returns:
        pd.DataFrame: DataFrame with handled missing values
    """
    df = df.copy()

    # For sales, profit, quantity, discount - fill with 0 if missing
    numeric_cols = ['sales', 'profit', 'quantity', 'discount']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0)

    # For categorical columns, fill with 'Unknown'
    categorical_cols = ['ship_mode', 'segment', 'country', 'city', 'state', 'region', 'category', 'sub_category', 'product_name']
    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].fillna('Unknown')

    return df

def convert_dates(df: pd.DataFrame, date_columns: List[str] = None) -> pd.DataFrame:
    """
    Convert date columns to datetime.

    Args:
        df (pd.DataFrame): Input DataFrame
        date_columns (List[str]): List of date column names. If None, tries common date columns.

    Returns:
        pd.DataFrame: DataFrame with converted dates
    """
    df = df.copy()

    if date_columns is None:
        date_columns = ['order_date', 'ship_date']

    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicate rows.

    Args:
        df (pd.DataFrame): Input DataFrame

    Returns:
        pd.DataFrame: DataFrame without duplicates
    """
    df = df.copy()
    initial_rows = len(df)
    df = df.drop_duplicates()
    final_rows = len(df)
    print(f"Removed {initial_rows - final_rows} duplicate rows")
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Complete data cleaning pipeline.

    Args:
        df (pd.DataFrame): Raw DataFrame

    Returns:
        pd.DataFrame: Cleaned DataFrame
    """
    df = clean_column_names(df)
    df = handle_missing_values(df)
    df = convert_dates(df)
    df = remove_duplicates(df)
    return df

# SQL equivalent for cleaning:
# UPDATE table SET column = LOWER(REPLACE(REPLACE(column, ' ', '_'), '-', '_')) WHERE column IS NOT NULL;
# UPDATE table SET sales = COALESCE(sales, 0), profit = COALESCE(profit, 0), ...;
# ALTER TABLE table ALTER COLUMN order_date TYPE DATE USING order_date::DATE;
# DELETE FROM table WHERE ctid NOT IN (SELECT min(ctid) FROM table GROUP BY all_columns);