import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df.shape)
print(df.columns.tolist())
print(df['status'].value_counts(dropna=False))
ok = df[df['status']=='ok']
print('ok rows:', len(ok))
print('unique codes in ok:', ok['code'].nunique() if 'code' in ok.columns else 'no code col')
print(ok['kw_人工智能'].isna().sum(), ok['kw_人工智能'].dtype)
print(ok['kw_人工智能'].describe())
print('total_chars missing:', ok['total_chars'].isna().sum() if 'total_chars' in ok.columns else 'n/a')
print(ok.head(3).to_string())
