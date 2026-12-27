import pandas as pd, numpy as np
ai = pd.read_csv("data/processed/ai_exposure.csv")
ok = ai[ai["status"]=="ok"]
print(len(ok))
ind = pd.read_csv("data/raw/industry_map.csv")
m = ok.merge(ind, on="symbol", how="left")
print("missing industry:", m["industry"].isna().sum())
print(m[m["industry"].isna()][["symbol","name"]].to_string())
print(m["industry"].value_counts().head(20).to_string())
print("金融行业 in ai sample:", (m["industry"]=="金融行业").sum())
