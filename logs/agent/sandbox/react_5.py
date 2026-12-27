import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
ok = df[df['status']=='ok']
print(ok[ok['kw_大模型']>0][['code','name','kw_大模型','kw_人工智能','ai_core_count']].to_string())
print('---')
print('status counts:'); print(df['status'].value_counts())
print('---')
# check any mention of chatgpt anywhere in core counts
print('rows with ai_core_count>0:', (ok['ai_core_count']>0).sum())
print('rows with kw_人工智能>0:', (ok['kw_人工智能']>0).sum())
