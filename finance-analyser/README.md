# Personal Finance Analyzer

This is a small Python project where I take a bank statement in CSV format, clean it up, tag each transaction with categories (like Food, Transport, Income, etc.), summarize the spending, and show a quick visualization. The idea was to have something simple that answers “Where did my money go this month?” without needing Excel formulas.

## Why I Built This

Most bank statements just dump data without any context. I wanted a script that could:

* Load a CSV file of transactions
* Categorize them automatically based on keywords
* Show how much I spent by category
* Show how much I earned vs spent overall

Nothing fancy, but useful and easy to explain in an interview.

## What It Can Do

* Reads CSV with pandas
* Cleans up date and amount columns
* Applies rule-based categories
* Summarizes spending by category
* Calculates net balance (income - expenses)
* Shows a bar chart using matplotlib

## Tech Used

* Python 3.x
* pandas
* matplotlib
* pytest (optional for tests)
* Jupyter Notebook (optional for exploration)

## Project Structure

finance-analyzer/
    data/
        sample_bank.csv
    src/
        load_data.py
        categorize.py
        summarize.py
        visualize.py
    notebooks/
        exploration.ipynb (optional)
    tests/
        test_categorization.py (optional)
    requirements.txt
    README.md

## How to Run

1. Clone the repo:

git clone <repo_url>
cd finance-analyzer

2. Install dependencies:

pip install -r requirements.txt

3. Run:

python test_load.py

It will print the category summary and open a bar chart window.

## Example Output

**Category Summary**

    Category   Amount
0   Shopping   -1200
1     Coffee    -320
2       Food    -450
3  Transport    -230
4     Income   25000

**Net Balance**

22800

## Things I Want to Add Later

* Monthly trend charts
* Custom category rules
* Config file for rules
* Simple Streamlit UI
* Support for multiple months/banks
* Export charts to PNG

## What I Learned

This project helped me practice:

* Reading and validating CSV data
* Working with pandas DataFrames
* Writing reusable modules instead of one big script
* Basic data visualization with matplotlib
* Thinking about real-life data cleaning scenarios
* Explaining a project end-to-end (useful for interviews)


