
import pandas as pd, gzip, os
for f in ['data/raw/index_000300.csv','data/raw/industry_map.csv','data/raw/stock_list.csv','data/processed/ai_exposure.csv']:
    print('='*70); print(f, os.path.getsize(f))
    df = pd.read_csv(f, nrows=5)
    print(df.columns.tolist())
    print(df.head(5).to_string())
    full = pd.read_csv(f)
    print('shape', full.shape)
    print(full.dtypes.to_dict())
    print('nulls', full.isna().sum().to_dict())
