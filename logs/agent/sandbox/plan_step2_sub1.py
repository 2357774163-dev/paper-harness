import pandas as pd
d = pd.read_csv('data/raw/stock_daily.csv.gz', nrows=5)
print(d.columns.tolist()); print(d.head().to_string())
