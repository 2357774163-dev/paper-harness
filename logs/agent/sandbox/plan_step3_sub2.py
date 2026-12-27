import pandas as pd, numpy as np
from pathlib import Path
ROOT = Path('.')
idx = pd.read_csv(ROOT/'data/raw/index_000300.csv', parse_dates=['date']).sort_values('date')
idx['rm'] = idx['close'].pct_change()
cal = idx.dropna(subset=['rm']).reset_index(drop=True)
cal_dates = cal['date'].tolist()
event_pos = next(i for i,d in enumerate(cal_dates) if d >= pd.Timestamp('2023-03-15'))
print('event date in cal:', cal_dates[event_pos], 'pos', event_pos)
est_dates = [cal_dates[p] for p in range(event_pos-250, event_pos-30+1) if 0<=p<len(cal_dates)]
print('est window start/end:', est_dates[0].date(), est_dates[-1].date())
print('n trading days in est window:', len(est_dates))
print('n calendar days:', (est_dates[-1]-est_dates[0]).days+1)
# check processed file n_est
g = pd.read_csv(ROOT/'data/processed/event_study_gpt4.csv')
print(g.columns.tolist())
print('n_est describe:'); print(g['n_est'].describe())
print('n_est max:', g['n_est'].max(), 'min:', g['n_est'].min(), 'n firms:', len(g))
print('share with n_est==221:', (g['n_est']==221).mean())
