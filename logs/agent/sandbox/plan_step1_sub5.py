
import pandas as pd, numpy as np
im = pd.read_csv('data/raw/industry_map.csv')
print(sorted(im['industry'].unique()))
print()
# financial industries?
fin = [x for x in im['industry'].unique() if any(k in x for k in ['银行','保险','证券','金融','信托'])]
print('financial-like:', fin)
print(im[im['industry'].isin(fin)].shape)
# ai_exposure
ai = pd.read_csv('data/processed/ai_exposure.csv')
print('ai status counts'); print(ai['status'].value_counts())
print(ai[ai['status']!='ok'].to_string())
print('ai_exposure_broad null rows:'); print(ai[ai['ai_exposure_broad'].isna()][['symbol','name','status','total_chars','ai_broad_count','ai_exposure_broad']].to_string())
print('ai_exposure_broad describe'); print(ai['ai_exposure_broad'].describe())
print('ai_exposure describe'); print(ai['ai_exposure'].describe())
# check formula
sub = ai.dropna(subset=['ai_exposure_broad'])
chk = sub['ai_broad_count']/sub['total_chars']*10000
print('formula max abs diff broad:', (chk-sub['ai_exposure_broad']).abs().max())
chk2 = sub['ai_core_count']/sub['total_chars']*10000
print('formula max abs diff core:', (chk2-sub['ai_exposure']).abs().max())
# overlap with industry map
print('ai symbols in industry_map:', ai['symbol'].isin(im['symbol']).sum(), 'of', len(ai))
print('ai symbols missing industry:', ai.loc[~ai['symbol'].isin(im['symbol']),'symbol'].tolist()[:20])
