import pandas as pd
d = pd.read_csv('data/raw/stock_daily.csv.gz', usecols=['date','symbol','close','turnover','amount'])
dates = sorted(d['date'].unique())
pos = {dt:i for i,dt in enumerate(dates)}
# check whether any stock has missing dates within the GPT4 estimation window
ev='2023-03-15'; i=pos[ev]
est = dates[i-250:i-29]
sub = d[d['date'].isin(est)]
cnt = sub.groupby('symbol').size()
print('est window len', len(est))
print(cnt.describe())
print('stocks with <120 obs in est window:', (cnt<120).sum())
# event window
ew = dates[i-10:i+11]
sub2 = d[d['date'].isin(ew)]
c2 = sub2.groupby('symbol').size()
print('evwin len', len(ew), c2.describe())
print('stocks with <16:', (c2<16).sum())
