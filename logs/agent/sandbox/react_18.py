import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
print(m[m['industry'].isna()]['symbol'].str[:2].value_counts())
print(im['symbol'].str[:2].value_counts())
print(im['symbol'].head(20).tolist())
print(im['symbol'].nunique(), len(im))
