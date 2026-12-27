import pandas as pd
ai = pd.read_csv('data/processed/ai_exposure.csv')
print(ai[ai['ai_exposure_broad'].isna()][['symbol','name','status','ai_exposure_broad']].to_string())
print(ai['symbol'].head(10).tolist())
sl = pd.read_csv('data/raw/stock_list.csv', dtype={'code':str})
print('list_date > 2021-09-01 count:', (sl['list_date']>'2021-09-01').sum())
print(sl['list_date'].sort_values().tail(5).tolist())
# check ST in ai names
print('ST in ai names:', ai['name'].str.contains('ST').sum())
print(ai[ai['name'].str.contains('ST')][['symbol','name']].to_string())
