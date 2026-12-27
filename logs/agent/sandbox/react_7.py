import pandas as pd, numpy as np
d = pd.read_csv("data/raw/stock_daily.csv.gz", parse_dates=["date"])
idx = pd.read_csv("data/raw/index_000300.csv", parse_dates=["date"]).sort_values("date")
idx["rm"]=idx["close"].pct_change()
cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
for ed in ["2023-03-15","2022-11-30","2022-06-15","2022-08-17","2022-09-15","2022-10-19"]:
    pos = next(i for i,x in enumerate(cal["date"]) if x>=pd.Timestamp(ed))
    print(ed, "pos", pos, "est range", cal["date"][max(0,pos-250)].date(), cal["date"][pos-30].date(), "n_est_avail", pos-30-max(0,pos-250)+1)
# stock coverage
sd = set(d["date"].unique()); cd=set(cal["date"])
print("stock dates", len(sd), "cal dates", len(cd), "cal not in stock:", len(cd-sd))
# per-stock obs count
cnt = d.groupby("symbol").size()
print(cnt.describe())
