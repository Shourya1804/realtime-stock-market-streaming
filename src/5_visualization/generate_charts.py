import pandas as pd
import plotly.express as px
import snowflake.connector

# ==========================================
# 1. Connect and Fetch Data from Snowflake
# ==========================================
print("Connecting to Snowflake...")
conn = snowflake.connector.connect(
    user="SHOURYAREDDY",
    password="Bentenoo7@1234",  # Replace with your password
    account="TKMAZJY-DM78032",
    warehouse="COMPUTE_WH",
    database="STOCK_MARKET_DB",
    schema="GOLD_LAYER",
)

query = "SELECT * FROM STOCK_PRICES ORDER BY TRADE_DATE ASC;"
df = pd.read_sql(query, conn)
conn.close()

# ==========================================
# 2. Build Interactive Plotly Charts
# ==========================================
print("Generating charts...")

# Line Chart: Closing Prices Over Time
fig_line = px.line(
    df,
    x="TRADE_DATE",
    y="CLOSE_PRICE",
    color="TICKER",
    markers=True,
    title="Daily Stock Closing Prices",
    template="plotly_white",
)

# Bar Chart: Total Volume Traded per Ticker
fig_bar = px.bar(
    df,
    x="TICKER",
    y="VOLUME",
    color="SECTOR",
    title="Trading Volume by Stock Ticker",
    template="plotly_white",
)

# ==========================================
# 3. View & Save the Graphs
# ==========================================
# Option A: Open interactive charts immediately in your default browser
fig_line.show()
fig_bar.show()

# Option B: Save as standalone HTML files (can be opened anytime without running code again)
fig_line.write_html("stock_closing_prices.html")
fig_bar.write_html("stock_trading_volume.html")

print(
    "Success! Charts opened in your browser and saved locally as HTML files."
)