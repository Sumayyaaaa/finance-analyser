import pandas as pd
from src.categorize import categorize_transactions


def test_category_rules():
    # Create fake dataframe with descriptions
    df = pd.DataFrame({
        "Date": ["2024-11-01", "2024-11-02"],
        "Description": ["Swiggy Order", "Uber Ride"],
        "Amount": [-450, -230]
    })

    df = categorize_transactions(df)

    assert df.loc[0, "Category"] == "Food"
    assert df.loc[1, "Category"] == "Transport"
