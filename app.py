import streamlit as st
import pandas as pd

st.title("Quick Expense Tracker")

# Initialize memory to hold items while the app is open
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Simple input boxes
item = st.text_input("Expense Name")
amount = st.number_input("Amount", min_value=0.0, step=10.0)

if st.button("Add Expense") and item:
    st.session_state.expenses.append({"Item": item, "Amount": amount})

# Display table and total
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.dataframe(df, use_container_width=True)
    st.metric("Total Spent", f"{df['Amount'].sum():.2f}")
