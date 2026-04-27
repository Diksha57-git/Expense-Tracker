import pandas as pd
import matplotlib.pyplot as plt


#Total expense
def get_total_expense(df):
    if df.empty:
        return 0
    return df[df["Type"] == "Expense"]["Amount"].sum()

#Category summary
def category_summary(df):
    if df.empty:
        return pd.DataFrame()

    expense_df = df[df["Type"] == "Expense"]
    return expense_df.groupby("Category")["Amount"].sum().reset_index()


def plot_bar_chart(df):
    if df.empty:
        return None

    summary = category_summary(df)
    if summary.empty:
        return None

    plt.figure(figsize=(8, 5))
    plt.bar(summary["Category"], summary["Amount"])
    plt.title("Category Wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)

    return plt


def plot_pie_chart(df):
    if df.empty:
        return None

    summary = category_summary(df)
    if summary.empty:
        return None

    plt.figure(figsize=(6, 6))
    plt.pie(summary["Amount"], labels=summary["Category"], autopct="%1.1f%%")
    plt.title("Expense Distribution")

    return plt

#Top spending insight
def top_spending_insight(df):
    """
    Returns highest spending category and amount
    """
    if df.empty:
        return None, 0

    expense_df = df[df["Type"] == "Expense"]

    if expense_df.empty:
        return None, 0

    summary = expense_df.groupby("Category")["Amount"].sum()

    top_category = summary.idxmax()
    top_amount = summary.max()

    return top_category, top_amount