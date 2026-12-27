
import pandas as pd
df = pd.read_csv('data/processed/ai_exposure.csv')
ok = df[df['status']=='ok']
valid = ok[ok['total_chars']>0]
print('ok & total_chars>0:', len(valid), 'unique', valid['symbol'].nunique())
print('ai_exposure non-null:', df['ai_exposure'].notna().sum())
print('ai_exposure_broad non-null:', df['ai_exposure_broad'].notna().sum())
# check step3 screen
s = pd.read_csv('data/processed/step3_sample_screen.csv')
print(s.to_string())
