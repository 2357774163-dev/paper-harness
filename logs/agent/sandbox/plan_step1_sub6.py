
import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
print('status counts:'); print(ai['status'].value_counts())
print('\nrows with status!=ok:'); print(ai[ai['status']!='ok'][['symbol','name','status','ai_exposure','ai_exposure_broad']].to_string())
print('\nai_exposure_broad nulls:', ai['ai_exposure_broad'].isna().sum())
print(ai.loc[ai['ai_exposure_broad'].isna(), ['symbol','name','status','total_chars','ai_broad_count','ai_exposure_broad']].to_string())
print('\nsummary broad:'); print(ai['ai_exposure_broad'].describe())
print('median broad', ai['ai_exposure_broad'].median())

ind = pd.read_csv('data/raw/industry_map.csv')
print('\nindustry n unique', ind['industry'].nunique())
print(ind['industry'].value_counts().head(15))
print('金融行业 count', (ind['industry']=='金融行业').sum())

sl = pd.read_csv('data/raw/stock_list.csv')
print('\nstock_list list_date max', sl['list_date'].max(), 'min', sl['list_date'].min())
print('n listed before 2021-09-01:', (sl['list_date']<'2021-09-01').sum())
print('ST names:', sl['name'].str.contains('ST').sum())
print(sl[sl['name'].str.contains('ST')].head(10).to_string())
print('\nsymbol overlap ai vs stock_list:', len(set(ai['symbol'])&set(sl['symbol'])))
print('symbol overlap ai vs industry:', len(set(ai['symbol'])&set(ind['symbol'])))
