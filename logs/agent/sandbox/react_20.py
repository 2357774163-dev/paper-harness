import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
print('with industry:', m['industry'].notna().sum(), 'of', len(m))
print('with industry & broad notna:', m[m['industry'].notna()]['ai_exposure_broad'].notna().sum())
# 296 target
print('broad notna:', m['ai_exposure_broad'].notna().sum())
