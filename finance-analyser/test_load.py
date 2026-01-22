from src.load_data import load_bank_data
import pandas as pd


def test_load_data_columns():
    df = load_bank_data("data/sample_bank.csv")
    assert set(["Date", "Description", "Amount"]).issubset(df.columns)
    assert df["Date"].dtype.kind == "M"  # M = datetime64 type


