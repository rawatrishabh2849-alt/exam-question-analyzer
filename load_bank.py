import pandas as pd


def read_bank(file):
    """Read an Excel question bank into a table."""
    bank = pd.read_excel(file)
    bank.columns = [str(c).strip().lower() for c in bank.columns]
    if "question" not in bank.columns:
        raise ValueError("The sheet needs a column named 'question'.")
    return bank.dropna(subset=["question"])
