import pandas as pd, numpy as np
d = pd.read_csv("data/processed/event_study_gpt4.csv")
print(d.columns.tolist())
print("N:", len(d))
print(d[["mcap_pre","size"]].describe().round(4))
print("size mean:", round(d["size"].mean(),4), "sd:", round(d["size"].std(),4))
print("min/max size:", round(d["size"].min(),4), round(d["size"].max(),4))
# 单位检查：mcap_pre 量级
print("mcap_pre median (亿元):", round(d["mcap_pre"].median()/1e8,2))
print("exp(size) median (亿元):", round(np.exp(d["size"].median())/1e8,2))
# 原始数据字段
raw = pd.read_csv("data/raw/stock_daily.csv.gz", nrows=5)
print(raw.columns.tolist()); print(raw.head(3).to_string())
