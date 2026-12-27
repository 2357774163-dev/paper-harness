import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
print('ai_ok', len(ai_ok), 'industry notna', m['industry'].notna().sum())
print('broad notna', ai_ok['ai_exposure_broad'].notna().sum())
# 296 = ai_ok with broad notna. So industry missing 55 -> filled with 未知
# check regression sample: 296
print('296 - 1 (TCL) =', 297-1)
