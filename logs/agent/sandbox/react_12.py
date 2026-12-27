import pandas as pd, numpy as np
d = pd.read_csv("data/raw/stock_daily.csv.gz", parse_dates=["date"])
g = d[d["symbol"]=="sz001979"].sort_values("date")
idx = pd.read_csv("data/raw/index_000300.csv", parse_dates=["date"]).sort_values("date")
idx["rm"]=idx["close"].pct_change()
cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
dates = cal["date"].tolist()
pos = next(i for i,x in enumerate(dates) if x>=pd.Timestamp("2022-11-30"))
win = [dates[pos+o] for o in range(-5,6)]
print("window dates:", [str(x.date()) for x in win])
sub = g[g["date"].isin(win)]
print(sub[["date","close","turnover","amount"]].to_string())
print("n in window:", len(sub))
