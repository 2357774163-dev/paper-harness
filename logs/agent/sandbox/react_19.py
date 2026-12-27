import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
miss = m[m['industry'].isna()]
print(miss['symbol'].tolist())
print('codes:', miss['code'].tolist())
# check if industry_map has these codes with different symbol format
print(im[im['symbol'].str.contains('300750|300760|603259')])
