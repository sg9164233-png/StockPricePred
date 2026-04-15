import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.title("📈 Stock Price Prediction App")

stock = st.text_input("Enter Stock Symbol", "AAPL")

# ✅ Download data
data = yf.download(stock, start='2015-01-01', end='2024-01-01')

# ✅ 🔥 FIX MULTI-INDEX (VERY IMPORTANT)
data.columns = data.columns.get_level_values(0)

st.subheader("Stock Data")
st.write(data.tail())

# Moving averages
data['MA50'] = data['Close'].rolling(50).mean()
data['MA100'] = data['Close'].rolling(100).mean()

st.subheader("Stock Trend")
st.line_chart(data[['Close', 'MA50', 'MA100']])