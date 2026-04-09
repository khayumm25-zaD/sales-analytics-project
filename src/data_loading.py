import pandas as pd
import os

def load_superstore_data(file_path: str) -> pd.DataFrame:
    """
    Load Superstore CSV data safely with error handling.

    Args:
        file_path (str): Path to the CSV file

    Returns:
        pd.DataFrame: Loaded DataFrame

    Raises:
        FileNotFoundError: If file doesn't exist
        pd.errors.EmptyDataError: If file is empty
        pd.errors.ParserError: If file cannot be parsed
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        df = pd.read_csv(file_path, encoding='utf-8')
        if df.empty:
            raise pd.errors.EmptyDataError("The CSV file is empty")
        return df
    except UnicodeDecodeError:
        # Try with latin-1 encoding if utf-8 fails
        try:
            df = pd.read_csv(file_path, encoding='latin-1')
            if df.empty:
                raise pd.errors.EmptyDataError("The CSV file is empty")
            return df
        except Exception as e:
            raise Exception(f"Error parsing CSV file with alternative encoding: {e}")
    except pd.errors.ParserError as e:
        raise pd.errors.ParserError(f"Error parsing CSV file: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error loading file: {e}")

# SQL equivalent:
# SELECT * FROM superstore;