from data_handler import load_data, save_data
from ml_model import predict_category

#Add expense
def add_expense(desc, amount, category, event_date):
    df = load_data()

    if category is None or category == "":
        category = predict_category(desc)

    new_data = {
        "Date": event_date.strftime("%Y-%m-%d"),
        "Type": "Expense",
        "Description": desc,
        "Amount": amount,
        "Category": category,
        "From": None,
        "To": None
    }

    df.loc[len(df)] = new_data
    save_data(df)
    print("Expense added successfully.")


# Add income
def add_income(desc, amount, category, event_date):
    df = load_data()

   
    if category is None or category == "":
        category = "Income"

    new_data = {
        "Date": event_date.strftime("%Y-%m-%d"),
        "Type": "Income",
        "Description": desc,
        "Amount": amount,
        "Category": category,
        "From": None,
        "To": None
    }

    df.loc[len(df)] = new_data
    save_data(df)
    print("Income added successfully.")


#Add transfer
def add_transfer(from_person, to_person, amount, desc, event_date):
    df = load_data()

    new_data = {
        "Date": event_date.strftime("%Y-%m-%d"),
        "Type": "Transfer",
        "Description": desc,
        "Amount": amount,
        "Category": "Transfer",
        "From": from_person,
        "To": to_person
    }

    df.loc[len(df)] = new_data
    save_data(df)
    print("Transfer added successfully.")

#Add savings
def add_savings(desc, amount, event_date):
    df = load_data()

    amount = float(amount)

    new_data = {
        "Date": event_date.strftime("%Y-%m-%d"),
        "Type": "Savings",
        "Description": desc,
        "Amount": amount,
        "Category": "Savings",
        "From": None,
        "To": None
    }

    df.loc[len(df)] = new_data
    save_data(df)
    
#View
def view_transactions():
    df = load_data()

    if df.empty:
        print("No transactions found.")
    else:
        print(df)


# for Testing 
if __name__ == "__main__":
    from datetime import date

    add_expense("Coffee", 50, "Food", date.today())
    add_income("Salary", 5000, "Salary", date.today())
    add_transfer("Me", "Friend", 200, "Loan", date.today())

    print("\nAll Transactions:")
    view_transactions()