
import pandas as pd, gzip
with gzip.open('data/raw/stock_daily.csv.gz','rt') as f:
    for i in range(6):
        print(f.readline().rstrip())
df = pd.read_csv('data/raw/stock_daily.csv.gz', nrows=200000)
print(df.columns.tolist())
print(df.dtypes.to_dict())
print(df.head(8).to_string())
print('nrows sample', len(df))
print('nulls', df.isna().sum().to_dict())
print('date range', df['date'].min(), df['date'].max())
print('n symbols', df['symbol'].nunique() if 'symbol' in df else 'NA')
