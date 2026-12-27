import pandas as pd
df = pd.read_csv('data/processed/regression_results.csv')
print(df.columns.tolist())
print(df[df.iloc[:,0].astype(str).str.contains('placebo', case=False)].to_string())
