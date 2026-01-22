def summarize_by_category(df):
    summary = df.groupby("Category")["Amount"].sum().reset_index()
    summary = summary.sort_values(by="Amount")
    return summary


def net_balance(df):
    return df["Amount"].sum()

