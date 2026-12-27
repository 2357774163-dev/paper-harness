import pandas as pd, numpy as np
d = pd.read_csv("data/raw/stock_daily.csv.gz", parse_dates=["date"])
# check whether close is 后复权 (adjusted) - look for big jumps
g = d[d["symbol"]=="sh600004"].sort_values("date")
g["ret"]=g["close"].pct_change()
print(g["ret"].describe())
print(g.nlargest(5,"ret")[["date","close","ret"]].to_string())
# check ST names
sl = pd.read_csv("data/raw/stock_list.csv", dtype={"code":str})
print(sl[sl["name"].astype(str).str.contains("ST")].shape)
print(sl["name"].astype(str).str.contains("ST").sum())
