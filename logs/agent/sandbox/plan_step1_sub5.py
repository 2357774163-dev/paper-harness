import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df.shape)
print(df.columns.tolist())
print(df['status'].value_counts())
print(df.head(3).to_string())
print('kw_人工智能' in df.columns)
