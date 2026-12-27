
import pandas as pd, numpy as np
daily = pd.read_csv('data/raw/stock_daily.csv.gz', parse_dates=['date'])
idx = pd.read_csv('data/raw/index_000300.csv', parse_dates=['date']).sort_values('date').reset_index(drop=True)
idx['rm'] = idx['close'].pct_change()
cal = idx.dropna(subset=['rm']).reset_index(drop=True)
dates = cal['date'].tolist()
ai = pd.read_csv('data/processed/ai_exposure.csv')
aiok = ai[(ai['status']=='ok') & ai['ai_exposure_broad'].notna()]
syms = set(aiok['symbol'])
d = daily[daily['symbol'].isin(syms)]
print('ai-sample daily rows', len(d), 'symbols', d['symbol'].nunique())
cnt = d.groupby('symbol').size()
print('obs per symbol min/med/max', cnt.min(), cnt.median(), cnt.max())
print('symbols with <401 obs:', (cnt<401).sum())
print(cnt[cnt<401].sort_values().head(20).to_string())
# check missing dates for those
for s in cnt[cnt<401].index[:5]:
    have = set(d[d['symbol']==s]['date'])
    miss = [x.date() for x in dates if x not in have]
    print(s, 'missing', len(miss), miss[:10])
