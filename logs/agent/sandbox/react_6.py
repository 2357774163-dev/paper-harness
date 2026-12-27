import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df.shape)
print(df['status'].value_counts(dropna=False))
print(df.columns.tolist())
