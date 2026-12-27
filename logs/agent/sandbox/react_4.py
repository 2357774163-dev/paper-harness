import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
ok = df[df['status']=='ok']
print('total rows', len(df), 'ok', len(ok))
for kw in ['kw_人工智能','kw_大模型','kw_ChatGPT','kw_生成式','kw_AIGC','kw_大语言模型']:
    n = (ok[kw]>0).sum()
    print(kw, n, round(n/len(ok)*100,2), 'total mentions', int(ok[kw].sum()))
