import pandas as pd
df = pd.read_csv("data/raw/index_000300.csv")
print(df.columns.tolist())
print(df.head(3))
print(df.tail(3))
df['date']=pd.to_datetime(df['date'])
df=df.sort_values('date').reset_index(drop=True)
df['ret']=df['close'].pct_change()
for d in ['2023-03-15','2022-11-30']:
    i=df.index[df['date']==d]
    print(d, i)
    if len(i):
        i=i[0]
        print(df.loc[i-1:i, ['date','close','ret']])
