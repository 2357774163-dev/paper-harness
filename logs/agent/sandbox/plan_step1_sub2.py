import pandas as pd
df = pd.read_csv('data/raw/index_000300.csv')
print(df.columns.tolist())
print(df.head(3).to_string())
print(df.tail(3).to_string())
print(df.shape)
print(df.dtypes)
