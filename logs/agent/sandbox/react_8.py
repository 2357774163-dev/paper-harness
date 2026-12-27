import pandas as pd, numpy as np
d = pd.read_csv("data/raw/stock_daily.csv.gz", parse_dates=["date"])
idx = pd.read_csv("data/raw/index_000300.csv", parse_dates=["date"]).sort_values("date")
idx["rm"]=idx["close"].pct_change()
cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
cd=set(cal["date"]); sd=set(d["date"].unique())
print("cal not in stock:", sorted(x.date() for x in (cd-sd)))
print("stock not in cal:", sorted(x.date() for x in (sd-cd)))
# check a stock with 166 obs
cnt = d.groupby("symbol").size().sort_values()
print(cnt.head(10))
s = cnt.index[0]
g = d[d["symbol"]==s].sort_values("date")
print(s, g["date"].min(), g["date"].max(), len(g))
# check turnover zero rows
print(d[d["turnover"]==0].head(10).to_string())
