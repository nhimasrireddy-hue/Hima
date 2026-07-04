import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(
    page_title="Stock Price Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Stock Price Dashboard")

ticker = st.text_input(
    "Enter Stock Symbol",
    value="TCS.NS"
).upper()

period = st.selectbox(
    "Select Time Period",
    [
        "1mo",
        "3mo",
        "6mo",
        "1y",
        "2y",
        "5y",
        "max"
    ],
    format_func=lambda x: {
        "1mo": "1 Month",
        "3mo": "3 Months",
        "6mo": "6 Months",
        "1y": "1 Year",
        "2y": "2 Years",
        "5y": "5 Years",
        "max": "Max"
    }[x]
)

interval_map = {
    "1mo": "1d",
    "3mo": "1d",
    "6mo": "1d",
    "1y": "1d",
    "2y": "1wk",
    "5y": "1wk",
    "max": "1mo"
}

try:
    data = yf.download(
        ticker,
        period=period,
        interval=interval_map[period],
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        st.error("No data found. Please check the stock symbol.")
        st.stop()

    latest_price = data["Close"].iloc[-1]
    previous_price = data["Close"].iloc[-2]

    change = latest_price - previous_price
    pct_change = (change / previous_price) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current Price",
        f"₹{latest_price:.2f}"
    )

    col2.metric(
        "Change",
        f"{change:.2f}",
        f"{pct_change:.2f}%"
    )

    col3.metric(
        "Volume",
        f"{int(data['Volume'].iloc[-1]):,}"
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            name="Close Price"
        )
    )

    fig.update_layout(
        title=f"{ticker} Closing Price",
        xaxis_title="Date",
        yaxis_title="Price",
        template="plotly_white",
        height=600,
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Data")
    st.dataframe(data.tail(10))

except Exception as e:
    st.error(f"Error: {e}")
