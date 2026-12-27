import pandas as pd
df = pd.read_csv("data/raw/index_000300.csv")
df['date']=pd.to_datetime(df['date'])
df=df.sort_values('date').reset_index(drop=True)
df['ret']=df['close'].pct_change()*100
for d in ['2023-03-15','2022-11-30']:
    r=df.loc[df['date']==d,'ret'].iloc[0]
    print(d, round(r,4), round(r,2))
