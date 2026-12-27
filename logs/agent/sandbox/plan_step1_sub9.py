
import pandas as pd, numpy as np
sl = pd.read_csv('data/raw/stock_list.csv')
ind = pd.read_csv('data/raw/industry_map.csv')
ai = pd.read_csv('data/processed/ai_exposure.csv')
m = sl.merge(ind, on='symbol', how='left')
print('industry nulls in stock_list merge:', m['industry'].isna().sum(), 'of', len(m))
print('金融行业 in stock_list:', (m['industry']=='金融行业').sum())
print('after drop fin:', (m['industry']!='金融行业').sum())
# ai sample industry
aiok = ai[(ai['status']=='ok') & ai['ai_exposure_broad'].notna()].copy()
aiok = aiok.merge(ind, on='symbol', how='left')
aiok['industry'] = aiok['industry'].fillna('未知')
print('\nai sample n', len(aiok))
vc = aiok['industry'].value_counts()
print('n industries', len(vc))
print(vc.to_string())
print('\nindustries with >=5:', (vc>=5).sum(), 'obs in them:', vc[vc>=5].sum())
print('未知 count:', vc.get('未知',0))
