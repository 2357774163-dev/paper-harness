import pandas as pd
ai = pd.read_csv('data/processed/ai_exposure.csv')
print(ai.loc[119, ['symbol','name','status','pages','total_chars','ai_core_count','ai_broad_count','ai_exposure','ai_exposure_broad']].to_string())
print(ai['ai_exposure_broad'].isna().sum(), ai['ai_exposure'].isna().sum())
print(ai['ai_broad_count'].isna().sum())
print(ai[ai['ai_exposure_broad'].isna()][['symbol','ai_broad_count','ai_exposure']].to_string())
