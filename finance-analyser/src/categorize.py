def categorize_transactions(df):

    # Define keyword-to-category mapping
    rules = {
        "Swiggy": "Food",
        "Zomato": "Food",
        "Starbucks": "Coffee",
        "Uber": "Transport",
        "Rapido": "Transport",
        "Amazon": "Shopping",
        "Myntra": "Shopping",
        "Flipkart": "Shopping",
        "Salary": "Income"
    }

    def assign_category(description):
        for keyword, category in rules.items():
            if keyword.lower() in description.lower():
                return category
        return "Other"

    df["Category"] = df["Description"].apply(assign_category)
    return df
