import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df['status'].value_counts(dropna=False))
print('n rows', len(df), 'unique symbol', df['symbol'].nunique())
print(df[df['status']!='ok'].to_string())
print(pd.read_csv('data/processed/step3_sample_screen.csv').to_string())
