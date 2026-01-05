import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
from src.chart_market_data import get_candlestick_chart

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Market Data Explorer",
    page_icon="📈",
    layout="wide"
)

# ---------------------------
# Header
# ---------------------------
st.title("📈 Market Data Explorer")
st.write("A simple Streamlit template for exploring market data.")

# ---------------------------
# Sidebar Controls
# ---------------------------
st.sidebar.header("Configuration")

ticker = st.sidebar.text_input("Stock / Asset Symbol", value="AAPL")
period = st.sidebar.selectbox(
    "Select Period",
    ["1d", "5d", "1mo", "6mo", "1y", "5y", "max"],
    index=4
)

interval = st.sidebar.selectbox(
    "Select Interval",
    ["1m", "5m", "15m", "1h", "1d", "1wk", "1mo"],
    index=4
)

# ---------------------------
# Fetch Data
# ---------------------------
@st.cache_data(show_spinner=True)
def load_data(symbol, period, interval):
    data = yf.download(symbol, period=period, interval=interval)
    return data

if ticker:
    st.subheader(f"📊 Price Chart: {ticker}")

    try:
        # Get data and visualize it
        data = yf.Ticker(ticker)
        currency = data.info["financialCurrency"]
        df = data.history(period=period, interval=interval)

        if df.empty:
            st.warning("No data found. Try another symbol.")
        else:
            # Show metrics
            fig = get_candlestick_chart(df, ticker, currency)

            # Show chart
            st.plotly_chart(fig)

    except Exception as e:
        st.error(f"Error fetching data: {e}")