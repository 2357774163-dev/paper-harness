import pandas as pd, numpy as np
sl = pd.read_csv("data/raw/stock_list.csv", dtype={"code":str})
print(sl["name"].astype(str).str.contains("st", case=False).sum())
print(sl[sl["name"].astype(str).str.contains("st", case=False)].head(20).to_string())
ind = pd.read_csv("data/raw/industry_map.csv")
print(ind["industry"].value_counts().to_string())
