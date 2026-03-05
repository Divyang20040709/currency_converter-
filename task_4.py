import streamlit as st
import requests

st.set_page_config(page_title="Currency Converter", page_icon="💱", layout="wide")

st.title("💱 Currency Converter")
st.write("Convert currencies instantly with live exchange rates")

# Fetch currency data
response = requests.get("https://v6.exchangerate-api.com/v6/9a2719c172785dcd7936001d/latest/USD")
data = response.json()

currencies = list(data["conversion_rates"].keys())

# Create centered layout
col1, col2, col3 = st.columns([1,2,1])

with col2:

    with st.container(border=True):

        st.subheader("🔄 Convert Currency")

        from_currency = st.selectbox("💰 From Currency", currencies)
        to_currency = st.selectbox("🏦 To Currency", currencies)

        amount = st.number_input("💵 Enter Amount", min_value=0.0, format="%.2f")

        if st.button("💱 Convert Now"):

            if from_currency and to_currency and amount:

                conversion_rate = data['conversion_rates'][to_currency] / data['conversion_rates'][from_currency]

                converted_amount = amount * conversion_rate

                st.success(
                    f"### ✅ {amount} {from_currency} = {converted_amount:.2f} {to_currency}"
                )

            else:
                st.error("⚠️ Please select currencies and enter amount")

st.divider()

st.caption("📊 Exchange rates provided by ExchangeRate API")
