import pandas as pd
df = pd.read_csv('data/processed/event_study_placebo.csv')
print(df.groupby('event_date')['car_m5p5'].apply(lambda s: s.notna().sum()))
print(df.groupby('event_date').size())
