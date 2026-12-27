
import pandas as pd, numpy as np
sl = pd.read_csv('data/raw/stock_list.csv')
ind = pd.read_csv('data/raw/industry_map.csv')
ai = pd.read_csv('data/processed/ai_exposure.csv')
print('stock_list n', len(sl), 'all list_date < 2021-09-01:', (sl['list_date']<'2021-09-01').all())
print('name contains ST/退:', sl['name'].str.contains('ST|退', na=False).sum())
m = sl.merge(ind, on='symbol', how='left')
print('merged industry nulls:', m['industry'].isna().sum())
print('金融行业:', (m['industry']=='金融行业').sum())
print('after drop fin:', len(m[m['industry']!='金融行业']))
print('industry_map symbols not in stock_list:', len(set(ind['symbol'])-set(sl['symbol'])))
# ai sample
aiok = ai[ai['status']=='ok']
print('\nai ok:', len(aiok), 'broad non-null:', aiok['ai_exposure_broad'].notna().sum())
print('ai ok & broad notna:', aiok['ai_exposure_broad'].notna().sum())
print('ai ok & broad notna & industry matched:', aiok[aiok['ai_exposure_broad'].notna()]['symbol'].isin(ind['symbol']).sum())
print('ai ok & broad notna & industry NOT matched:', (~aiok[aiok['ai_exposure_broad'].notna()]['symbol'].isin(ind['symbol'])).sum())
print('ai ok & broad notna & in stock_list:', aiok[aiok['ai_exposure_broad'].notna()]['symbol'].isin(sl['symbol']).sum())
# check TCL科技 total_chars=0
print('\nTCL row:'); print(ai[ai['symbol']=='sz000100'][['symbol','name','status','total_chars','ai_broad_count','ai_exposure_broad']].to_string())
