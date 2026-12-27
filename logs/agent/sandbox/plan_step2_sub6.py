import pandas as pd
d = pd.read_csv('data/raw/stock_daily.csv.gz', usecols=['date','symbol','close','turnover','amount'])
idx = pd.read_csv('data/raw/index_000300.csv', usecols=['date','close'])
dates = sorted(d['date'].unique())
pos = {dt:i for i,dt in enumerate(dates)}
for ev in ['2023-03-15','2022-11-30','2022-06-15','2022-08-17','2022-09-15','2022-10-19']:
    i = pos[ev]
    print(ev, i, 'est window', dates[i-250], dates[i-30], 'evwin', dates[i-10], dates[i+10])
print('total dates', len(dates))
