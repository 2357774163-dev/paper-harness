import pandas as pd
d = pd.read_csv('data/raw/stock_daily.csv.gz', usecols=['date','symbol','close','turnover','amount'])
dates = sorted(d['date'].unique())
pos = {dt:i for i,dt in enumerate(dates)}
ev='2023-03-15'; i=pos[ev]
est = dates[i-250:i-29]
sub = d[d['date'].isin(est)]
cnt = sub.groupby('symbol').size()
print(cnt[cnt<120])
ew = dates[i-10:i+11]
c2 = d[d['date'].isin(ew)].groupby('symbol').size()
print(c2[c2<16])
# also check the 4 placebo windows for missing
for ev in ['2022-06-15','2022-08-17','2022-09-15','2022-10-19','2022-11-30']:
    i=pos[ev]; est=dates[max(0,i-250):i-29]
    c=d[d['date'].isin(est)].groupby('symbol').size()
    print(ev, 'estlen',len(est), 'n<120:', (c<120).sum(), 'min', c.min())
