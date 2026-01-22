import matplotlib.pyplot as plt


def plot_category_summary(summary_df):
    """
    Plots a bar chart of spending/income by category.
    summary_df must contain ['Category', 'Amount'].
    """
    plt.figure(figsize=(8, 5))
    plt.bar(summary_df["Category"], summary_df["Amount"])
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
