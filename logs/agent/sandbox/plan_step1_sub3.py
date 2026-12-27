import pandas as pd
idx = pd.read_csv('data/raw/index_000300.csv', parse_dates=['date']).sort_values('date').reset_index(drop=True)
idx['rm'] = idx['close'].pct_change()
for d in ['2023-03-15','2022-11-30']:
    sub = idx[idx['date']==d]
    print(d, sub[['date','close','rm']].to_string(index=False))
    if len(sub)==0:
        print('missing; nearby:')
        print(idx[(idx['date']>=pd.Timestamp(d)-pd.Timedelta(days=5))&(idx['date']<=pd.Timestamp(d)+pd.Timedelta(days=5))][['date','close','rm']].to_string(index=False))
print(idx['date'].min(), idx['date'].max())
