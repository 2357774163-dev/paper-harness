import pandas as pd
df = pd.read_csv('data/processed/event_study_placebo.csv')
print(df.columns.tolist())
print(df.head(3))
print(df.groupby('event_date')['car_m5_p5'].apply(lambda s: s.notna().sum()) if 'car_m5_p5' in df.columns else df.groupby(df.columns[1]).size())
