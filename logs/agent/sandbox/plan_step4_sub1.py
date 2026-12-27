
import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
ok = df[df['status']=='ok'].copy()
print('ok rows:', len(ok), 'unique codes:', ok['code'].nunique())
hit = ok[ok['kw_人工智能']>0]
print('kw_人工智能>0 rows:', len(hit), 'unique codes:', hit['code'].nunique())
print('kw_人工智能 NaN:', ok['kw_人工智能'].isna().sum())
print('sum kw_人工智能:', ok['kw_人工智能'].sum())
# core count >0
print('ai_core_count>0:', (ok['ai_core_count']>0).sum())
print('ai_broad_count>0:', (ok['ai_broad_count']>0).sum())
# check whether core hits all from 人工智能
core_cols=[c for c in ok.columns if c.startswith('kw_')]
print(core_cols)
other = ok[(ok['ai_core_count']>0) & (ok['kw_人工智能']==0)]
print('core>0 but 人工智能==0:', len(other))
print(other[['code','name']+core_cols].head(20).to_string())
