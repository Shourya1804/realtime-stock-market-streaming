import streamlit as st
import snowflake.connector
import pandas as pd
import plotly.express as px

# Streamlit Page Setup
st.set_page_config(page_title="Stock Market Analytics", layout="wide")
st.title("📈 Real-Time Stock Market & Pipeline Analytics")

# 1. Connect to Snowflake
@st.cache_data
def load_data():
    conn = snowflake.connector.connect(
        user="SHOURYAREDDY",
        password="Bentenoo7@1234", # Replace with your password
        account="TKMAZJY-DM78032",
        warehouse="COMPUTE_WH",
        database="STOCK_MARKET_DB",
        schema="GOLD_LAYER"
    )
    query = "SELECT * FROM STOCK_PRICES;"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

try:
    df = load_data()

    # 2. Key Metrics Row
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records", len(df))
    col2.metric("Avg Close Price", f"${df['CLOSE_PRICE'].mean():.2f}")
    col3.metric("Total Volume Traded", f"{df['VOLUME'].sum():,}")

    st.markdown("---")

    # 3. Interactive Line Chart
    st.subheader("Stock Closing Prices Over Time")
    fig = px.line(
        df, 
        x="TRADE_DATE", 
        y="CLOSE_PRICE", 
        color="TICKER", 
        markers=True,
        title="Daily Stock Closing Prices"
    )
    st.plotly_chart(fig, use_container_width=True)

    # 4. Raw Data View
    with st.expander("View Gold Layer Table in Snowflake"):
        st.dataframe(df)

except Exception as e:
    st.error(f"Failed to connect to Snowflake: {e}")