import streamlit as st
import json
import requests

st.title("Currency Converter App")
# Get the list of available currencies
response = requests.get(' https://v6.exchangerate-api.com/v6/9a2719c172785dcd7936001d/latest/USD')
data = response.json()
currencies = data['conversion_rates'].keys()
# Create dropdowns for selecting currencies
from_currency = st.selectbox("From Currency", currencies)
to_currency = st.selectbox("To Currency", currencies)

# Get the amount to convert
amount = st.number_input("Amount", min_value=0.0, format="%.2f")
# Perform the conversion
if st.button("Convert"):
    if from_currency and to_currency and amount:
        conversion_rate = data['conversion_rates'][to_currency] / data['conversion_rates'][from_currency]
        converted_amount = amount * conversion_rate
        st.success(f"{amount} {from_currency} is equal to {converted_amount:.2f} {to_currency}")
    else:
        st.error("Please select both currencies and enter a valid amount.")
