import pandas as pd
d = pd.read_csv('data/raw/stock_daily.csv.gz', usecols=['date','symbol','close','turnover','amount'])
dates = sorted(d['date'].unique())
pos = {dt:i for i,dt in enumerate(dates)}
for ev in ['2022-10-19','2022-11-30']:
    i=pos[ev]; est=dates[max(0,i-250):i-29]
    c=d[d['date'].isin(est)].groupby('symbol').size()
    print(ev, c[c<120])
# check sz000670 and sz002184 presence
for s in ['sz000670','sz002184']:
    x=d[d['symbol']==s]
    print(s, len(x), x['date'].min(), x['date'].max())
