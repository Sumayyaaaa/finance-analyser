import pandas as pd
from pathlib import Path


def load_bank_data(csv_path):

    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"File not found: {csv_path}")

    df = pd.read_csv(csv_path)

    # Validate required columns
    required_cols = {'Date', 'Description', 'Amount'}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"CSV must contain columns: {required_cols}")

    # Convert Date to datetime
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Drop rows where Date conversion failed
    df = df.dropna(subset=['Date'])

    # Ensure numeric amounts
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df = df.dropna(subset=['Amount'])

    return df
