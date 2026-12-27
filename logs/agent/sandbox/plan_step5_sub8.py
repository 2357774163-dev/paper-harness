import numpy as np, pandas as pd, statsmodels.api as sm
OUT='agent/outputs/plan_execute/'
CTRL=['size','turnover_mean','vol','momentum','beta']; Y='car_m5p5'
pl=pd.read_csv(OUT+'panel_placebo.csv')
DATES=['2022-06-15','2022-08-17','2022-09-15','2022-10-19']

# 口径G: 合并FE + 用 ai_exposure_broad 原始值(未取log)
print('--- G: 合并FE + 原始 ai_exposure_broad ---')
for dt in DATES:
    sub=pl[pl.event_date==dt].copy()
    d=sub.dropna(subset=[Y,'ai_exposure_broad']+CTRL+['ind_fe'])
    X=pd.concat([d[['ai_exposure_broad']+CTRL].astype(float), pd.get_dummies(d['ind_fe'],prefix='ind',drop_first=True).astype(float)],axis=1)
    X=sm.add_constant(X,has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    print(dt, m.nobs, '%.6f'%m.params['ai_exposure_broad'], '%.6f'%m.pvalues['ai_exposure_broad'])

# 口径H: 合并FE + 用 ln_ai_core (核心口径)
print('--- H: 合并FE + ln_ai_core ---')
for dt in DATES:
    sub=pl[pl.event_date==dt].copy()
    sub['core_z']=(sub['ln_ai_core']-sub['ln_ai_core'].mean())/sub['ln_ai_core'].std(ddof=1)
    d=sub.dropna(subset=[Y,'core_z']+CTRL+['ind_fe'])
    X=pd.concat([d[['core_z']+CTRL].astype(float), pd.get_dummies(d['ind_fe'],prefix='ind',drop_first=True).astype(float)],axis=1)
    X=sm.add_constant(X,has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    print(dt, m.nobs, '%.6f'%m.params['core_z'], '%.6f'%m.pvalues['core_z'])

# 口径I: 合并FE + 无行业FE(仅控制变量)
print('--- I: 无行业FE ---')
for dt in DATES:
    sub=pl[pl.event_date==dt].copy()
    d=sub.dropna(subset=[Y,'ai_z']+CTRL)
    X=sm.add_constant(d[['ai_z']+CTRL].astype(float),has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    print(dt, m.nobs, '%.6f'%m.params['ai_z'], '%.6f'%m.pvalues['ai_z'])
