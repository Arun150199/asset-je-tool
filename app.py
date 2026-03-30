import streamlit as st

st.title("Asset Purchase → Journal Entry Generator")

st.write("Enter details from Closing Disclosure / ALTA Statement")

# Inputs
purchase_price = st.number_input("Purchase Price", value=0.0)
loan_amount = st.number_input("Loan Amount", value=0.0)
transfer_tax = st.number_input("Transfer Tax (Capitalized)", value=0.0)
title_fees = st.number_input("Title & Recording Fees (Capitalized)", value=0.0)
interest = st.number_input("Interest (Expense)", value=0.0)
insurance = st.number_input("Insurance (Expense)", value=0.0)
cash_to_close = st.number_input("Cash to Close", value=0.0)

# Button
if st.button("Generate Journal Entry"):

    capitalized_cost = transfer_tax + title_fees
    total_expense = interest + insurance

    st.subheader("Summary")
    st.write(f"Capitalized Cost: ${capitalized_cost:,.2f}")
    st.write(f"Expense: ${total_expense:,.2f}")

    st.subheader("Journal Entry")

    st.code(f"""
Dr Property / Building        {purchase_price:,.2f}
Dr Capitalized Costs          {capitalized_cost:,.2f}
Dr Expense                    {total_expense:,.2f}

Cr Loan Payable              {loan_amount:,.2f}
Cr Cash                      {cash_to_close:,.2f}
""")
