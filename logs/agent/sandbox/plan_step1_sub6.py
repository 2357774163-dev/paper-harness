import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
print(df[df['status']!='ok'][['symbol','code','name','status','ann_title','ann_date']].to_string())
print('---step3 sample screen---')
print(open('data/processed/step3_sample_screen.csv').read())
