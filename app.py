
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CB Signal Bot",
    page_icon="📊",
    layout="wide"
)

st.title("CB Signal Bot")
st.subheader("Gold & Forex Trading Signal Dashboard")

st.info("Demo Mode: Live market connection is not configured yet.")

symbol = st.selectbox(
    "Select Market",
    ["XAUUSD", "EURUSD", "GBPUSD", "USDJPY"]
)

timeframe = st.selectbox(
    "Select Timeframe",
    ["1 Minute", "5 Minutes", "15 Minutes", "1 Hour"]
)

st.write("### Market Analysis")

col1, col2 = st.columns(2)

with col1:
    st.metric("Market", symbol)

with col2:
    st.metric("Timeframe", timeframe)

st.write("### Trading Signal")

st.warning("WAIT — Live data not connected")

st.write("### Technical Indicators")

indicators = pd.DataFrame({
    "Indicator": [
        "RSI",
        "MACD",
        "EMA",
        "Support",
        "Resistance",
        "Order Block"
    ],
    "Status": [
        "Waiting for data",
        "Waiting for data",
        "Waiting for data",
        "Waiting for data",
        "Waiting for data",
        "Waiting for data"
    ]
})

st.dataframe(indicators, use_container_width=True)

st.write("### Risk Management")

st.write("Entry Price: Waiting for live data")
st.write("Stop Loss: Waiting for analysis")
st.write("Take Profit: Waiting for analysis")

st.caption(
    "CB Signal Bot | Signal Only | No Automatic Trading"
)
