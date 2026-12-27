import numpy as np, pandas as pd, statsmodels.api as sm
OUT='agent/outputs/plan_execute/'
CTRL=['size','turnover_mean','vol','momentum','beta']; Y='car_m5p5'
pl=pd.read_csv(OUT+'panel_placebo.csv')
DATES=['2022-06-15','2022-08-17','2022-09-15','2022-10-19']

def run(sub, fe_col, xkey='ai_z'):
    d=sub.dropna(subset=[Y,xkey]+CTRL+[fe_col]).copy()
    X=d[[xkey]+CTRL].astype(float)
    X=pd.concat([X, pd.get_dummies(d[fe_col],prefix='ind',drop_first=True).astype(float)],axis=1)
    X=sm.add_constant(X,has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    return m.nobs, m.params[xkey], m.pvalues[xkey]

# 口径D: 合并样本统一 FE 分组, 但用未标准化 ln_ai_broad 作为解释变量
print('--- D: 合并FE + 未标准化 ln_ai_broad ---')
for dt in DATES:
    print(dt, ['%.6f'%v if isinstance(v,float) else v for v in run(pl[pl.event_date==dt],'ind_fe','ln_ai_broad')])

# 口径E: 合并FE + 无控制变量
print('--- E: 合并FE + 无控制变量 ---')
for dt in DATES:
    sub=pl[pl.event_date==dt].copy()
    d=sub.dropna(subset=[Y,'ai_z','ind_fe'])
    X=pd.concat([d[['ai_z']].astype(float), pd.get_dummies(d['ind_fe'],prefix='ind',drop_first=True).astype(float)],axis=1)
    X=sm.add_constant(X,has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    print(dt, m.nobs, '%.6f'%m.params['ai_z'], '%.6f'%m.pvalues['ai_z'])

# 口径F: 合并FE + 用 car_m1p1 或 car_m10p10
for y in ['car_m1p1','car_m10p10']:
    print('--- F: 合并FE + Y =',y,'---')
    for dt in DATES:
        sub=pl[pl.event_date==dt].copy()
        d=sub.dropna(subset=[y,'ai_z']+CTRL+['ind_fe'])
        X=pd.concat([d[['ai_z']+CTRL].astype(float), pd.get_dummies(d['ind_fe'],prefix='ind',drop_first=True).astype(float)],axis=1)
        X=sm.add_constant(X,has_constant='add')
        m=sm.OLS(d[y].astype(float),X).fit(cov_type='HC1')
        print(dt, m.nobs, '%.6f'%m.params['ai_z'], '%.6f'%m.pvalues['ai_z'])
