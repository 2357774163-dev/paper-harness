
import pandas as pd, numpy as np
idx = pd.read_csv('data/raw/index_000300.csv', parse_dates=['date']).sort_values('date').reset_index(drop=True)
idx['rm'] = idx['close'].pct_change()
cal = idx.dropna(subset=['rm']).reset_index(drop=True)
dates = cal['date'].tolist()
print('cal len', len(cal), dates[0].date(), dates[-1].date())
for ev in ['2023-03-15','2022-11-30','2022-06-15','2022-08-17','2022-09-15','2022-10-19']:
    ts = pd.Timestamp(ev)
    pos = next(i for i,d in enumerate(dates) if d>=ts)
    print(ev, 'pos', pos, 'cal date at pos', dates[pos].date(), 'exact match', dates[pos]==ts,
          '| est start', dates[pos-250].date() if pos-250>=0 else 'OOB',
          '| est end', dates[pos-30].date(),
          '| win -10', dates[pos-10].date(), 'win +10', dates[pos+10].date() if pos+10<len(dates) else 'OOB')
# check stock trading dates vs index
daily = pd.read_csv('data/raw/stock_daily.csv.gz', usecols=['date','symbol'])
sd = set(daily['date'].unique()); idd = set(idx['date'].dt.strftime('%Y-%m-%d'))
print('\nindex dates not in stock:', sorted(idd-sd))
print('stock dates not in index:', sorted(sd-idd))
