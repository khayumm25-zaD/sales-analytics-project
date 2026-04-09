import pandas as pd

def extract_date_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract year, month, and other date features.

    Args:
        df (pd.DataFrame): Input DataFrame with date columns

    Returns:
        pd.DataFrame: DataFrame with additional date features
    """
    df = df.copy()

    if 'order_date' in df.columns:
        df['order_year'] = df['order_date'].dt.year
        df['order_month'] = df['order_date'].dt.month
        df['order_day'] = df['order_date'].dt.day
        df['order_day_of_week'] = df['order_date'].dt.day_name()

    if 'ship_date' in df.columns:
        df['ship_year'] = df['ship_date'].dt.year
        df['ship_month'] = df['ship_date'].dt.month
        df['ship_day'] = df['ship_date'].dt.day

    return df

def create_profit_margin(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create profit margin feature.

    Args:
        df (pd.DataFrame): Input DataFrame with sales and profit columns

    Returns:
        pd.DataFrame: DataFrame with profit_margin column
    """
    df = df.copy()

    if 'sales' in df.columns and 'profit' in df.columns:
        # Avoid division by zero
        df['profit_margin'] = df['profit'] / df['sales'].replace(0, pd.NA)
        df['profit_margin'] = df['profit_margin'].fillna(0)

    return df

def create_order_processing_time(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create order processing time feature (days between order and ship).

    Args:
        df (pd.DataFrame): Input DataFrame with order_date and ship_date

    Returns:
        pd.DataFrame: DataFrame with processing_time_days column
    """
    df = df.copy()

    if 'order_date' in df.columns and 'ship_date' in df.columns:
        df['processing_time_days'] = (df['ship_date'] - df['order_date']).dt.days
        # Handle negative values (ship before order) as 0
        df['processing_time_days'] = df['processing_time_days'].clip(lower=0)

    return df

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Complete feature engineering pipeline.

    Args:
        df (pd.DataFrame): Cleaned DataFrame

    Returns:
        pd.DataFrame: DataFrame with engineered features
    """
    df = extract_date_features(df)
    df = create_profit_margin(df)
    df = create_order_processing_time(df)
    return df

# SQL equivalent:
# SELECT *,
#        EXTRACT(YEAR FROM order_date) as order_year,
#        EXTRACT(MONTH FROM order_date) as order_month,
#        profit / NULLIF(sales, 0) as profit_margin,
#        (ship_date - order_date) as processing_time_days
# FROM table;