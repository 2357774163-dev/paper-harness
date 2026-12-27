
import pandas as pd, gzip
df = pd.read_csv('data/raw/stock_daily.csv.gz')
print('shape', df.shape)
print('symbols', df['symbol'].nunique())
print('date range', df['date'].min(), df['date'].max())
print('n dates', df['date'].nunique())
print('nulls', df.isna().sum().to_dict())
print('dup (symbol,date)', df.duplicated(['symbol','date']).sum())
# trading calendar from index
idx = pd.read_csv('data/raw/index_000300.csv')
print('index dates', idx['date'].min(), idx['date'].max(), idx['date'].nunique())
print('stock dates == index dates?', set(df['date'].unique())==set(idx['date'].unique()))
print('dates in stock not in index', len(set(df['date'].unique())-set(idx['date'].unique())))
print('dates in index not in stock', len(set(idx['date'].unique())-set(df['date'].unique())))
# per-symbol obs count
cnt = df.groupby('symbol').size()
print('obs per symbol: min',cnt.min(),'median',cnt.median(),'max',cnt.max())
print(cnt.describe())
