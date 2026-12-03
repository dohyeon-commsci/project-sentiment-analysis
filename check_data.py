# import pandas as pd

# df = pd.read_parquet("data/raw/transcripts_clean.parquet")

# col = "ticker"
# counts = df[col].value_counts()

# print(counts.get("TSLA", 0))

# tsla = df[df[col] == "TSLA"]
# print(tsla[["call_date"]].sort_values("call_date"))


import yfinance as yf

d = yf.Ticker("AAPL").get_earnings_dates(limit=40)
print(len(d))
print(d.index.min(), d.index.max())
print(d.head(10))
print(d.tail(5))
