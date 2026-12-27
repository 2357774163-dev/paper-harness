import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df.shape)
print(df.columns.tolist())
print(df.head(3).to_string())
