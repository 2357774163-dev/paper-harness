import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
print('ai_ok', len(ai_ok), 'with industry', m['industry'].notna().sum())
print('ai_exposure_broad NaN:', ai_ok['ai_exposure_broad'].isna().sum())
print('ai_exposure NaN:', ai_ok['ai_exposure'].isna().sum())
# 296 = 297 - 1 (TCL科技 total_chars=0)
print(ai_ok[ai_ok['ai_exposure_broad'].isna()][['symbol','name','total_chars']])
