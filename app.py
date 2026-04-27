import streamlit as st
import pandas as pd

from auth import login_user, register_user
from data_handler import load_data
from tracker_functions import add_expense, add_income, add_transfer, add_savings
from ml_model import predict_category
from utils import CATEGORIES
from analysis import (
    get_total_expense,
    category_summary,
    plot_bar_chart,
    plot_pie_chart,
    top_spending_insight
)

st.set_page_config(page_title="Expense Tracker", layout="wide")



if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "show_form" not in st.session_state:
    st.session_state.show_form = False

if "username" not in st.session_state:
    st.session_state.username = None

#Login page
def login_page():
    st.title("🔐 Expense Tracker Login")

    option = st.radio("Choose", ["Login", "Register"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Login":
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username  # 🔥 IMPORTANT
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

    else:
        if st.button("Register"):
            success, msg = register_user(username, password)

            if success:
                st.success(msg)
            else:
                st.error(msg)


#Block App until login
if not st.session_state.logged_in:
    login_page()
    st.stop()

#Load Data
def get_data():
    df = load_data()

    if df is None:
        df = pd.DataFrame(columns=[
            "Date", "Type", "Description",
            "Amount", "Category", "From", "To"
        ])

    if not df.empty:
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    return df



st.sidebar.title("Menu")

# show user
st.sidebar.write(f"👤 {st.session_state.username}")

menu = st.sidebar.radio("Go to", ["Dashboard", "Transactions", "View Expenses"])

#Log out button
st.sidebar.divider()
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.username = None
    st.rerun()

#Dashboard
if menu == "Dashboard":

    st.title("📊 Dashboard")

    df = get_data()

    total_expense = get_total_expense(df)
    total_income = df[df["Type"] == "Income"]["Amount"].sum() if not df.empty else 0
    total_savings_added = df[df["Type"] == "Savings"]["Amount"].sum() if not df.empty else 0

    total_savings = total_income - total_expense + total_savings_added

    col1, col2 = st.columns(2)
    col1.metric("Total Expense", total_expense)
    col2.metric("Total Savings", total_savings)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Bar Chart")
        fig = plot_bar_chart(df)
        if fig:
            st.pyplot(fig)

    with col2:
        st.subheader("🥧 Pie Chart")
        fig = plot_pie_chart(df)
        if fig:
            st.pyplot(fig)

    st.divider()

    st.subheader("Category Summary")
    st.dataframe(category_summary(df))

    st.divider()

    st.subheader("🔥 Top Spending Insight")
    category, amount = top_spending_insight(df)

    if category:
        st.success(f"You spent the most on **{category}** → ₹{amount}")
    else:
        st.info("No expense data available yet")


#Transactions
elif menu == "Transactions":

    st.title("💳 Transactions")

    if st.button("➕ Add Transaction"):
        st.session_state.show_form = True

    if st.session_state.show_form:

        txn_type = st.radio(
            "Type",
            ["Expense", "Income", "Transfer", "Savings"],
            horizontal=True
        )

        # -------- EXPENSE / INCOME --------
        if txn_type in ["Expense", "Income"]:

            col1, col2 = st.columns(2)

            with col1:
                amount = st.number_input("Amount", min_value=0.0)

            with col2:
                desc = st.text_input("Description")

            category_choice = st.selectbox("Category", CATEGORIES)
            event_date = st.date_input("Date")

            if txn_type == "Expense" and desc:
                predicted = predict_category(desc)
                final_category = predicted if category_choice == "Other" else category_choice
                st.info(f"Auto detected: {predicted}")
            else:
                final_category = category_choice

            if st.button("Save"):
                if txn_type == "Expense":
                    add_expense(desc, amount, final_category, event_date)
                else:
                    add_income(desc, amount, final_category, event_date)

                st.success("Saved!")
                st.session_state.show_form = False
                st.rerun()

        # -------- TRANSFER --------
        elif txn_type == "Transfer":

            col1, col_mid, col2 = st.columns([4, 1, 4])

            with col1:
                from_person = st.text_input("From")

            with col_mid:
                st.markdown("<h3 style='text-align:center;margin-top:30px;'>➡️</h3>", unsafe_allow_html=True)

            with col2:
                to_person = st.text_input("To")

            amount = st.number_input("Amount", min_value=0.0)
            desc = st.text_input("Description")
            event_date = st.date_input("Date")

            if st.button("Save Transfer"):
                add_transfer(from_person, to_person, amount, desc, event_date)

                st.success("Transfer saved!")
                st.session_state.show_form = False
                st.rerun()

        # -------- SAVINGS --------
        elif txn_type == "Savings":

            col1, col2 = st.columns(2)

            with col1:
                amount = st.number_input("Amount", min_value=0.0)

            with col2:
                desc = st.text_input("Description")

            event_date = st.date_input("Date")

            if st.button("Save Savings"):
                add_savings(desc, amount, event_date)

                st.success("Savings added!")
                st.session_state.show_form = False
                st.rerun()

        if st.button("Close"):
            st.session_state.show_form = False
            st.rerun()


#View expense
elif menu == "View Expenses":

    st.title("📅 View Expenses")

    df = get_data()

    if df.empty:
        st.info("No transactions found.")
    else:
        st.dataframe(df)