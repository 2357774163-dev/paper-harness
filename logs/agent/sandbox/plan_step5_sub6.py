import numpy as np, pandas as pd, statsmodels.api as sm
OUT='agent/outputs/plan_execute/'
CTRL=['size','turnover_mean','vol','momentum','beta']; Y='car_m5p5'
pl=pd.read_csv(OUT+'panel_placebo.csv')
DATES=['2022-06-15','2022-08-17','2022-09-15','2022-10-19']

def run(sub, fe_col):
    d=sub.dropna(subset=[Y,'ai_z']+CTRL+[fe_col]).copy()
    X=d[['ai_z']+CTRL].astype(float)
    X=pd.concat([X, pd.get_dummies(d[fe_col],prefix='ind',drop_first=True).astype(float)],axis=1)
    X=sm.add_constant(X,has_constant='add')
    m=sm.OLS(d[Y].astype(float),X).fit(cov_type='HC1')
    return m.nobs, m.params['ai_z'], m.bse['ai_z'], m.pvalues['ai_z'], d[fe_col].nunique()

# 口径A: 合并样本统一分组(当前)
print('--- A: 合并样本统一 FE 分组 ---')
for dt in DATES:
    print(dt, ['%.6f'%v if isinstance(v,float) else v for v in run(pl[pl.event_date==dt],'ind_fe')])

# 口径B: 每个事件子样本内单独确定 FE 分组
print('--- B: 子样本内单独 FE 分组 ---')
for dt in DATES:
    sub=pl[pl.event_date==dt].copy()
    vc=sub['industry'].value_counts(); keep=set(vc[vc>=5].index)
    sub['ind_fe2']=np.where(sub['industry'].isin(keep), sub['industry'],'其他')
    print(dt, ['%.6f'%v if isinstance(v,float) else v for v in run(sub,'ind_fe2')])

# 口径C: 合并样本统一分组, 但 ai_z 用合并样本整体 z-score
print('--- C: 合并样本统一 FE + 合并样本整体 z-score ---')
pl2=pl.copy()
pl2['ai_z_all']=(pl2['ln_ai_broad']-pl2['ln_ai_broad'].mean())/pl2['ln_ai_broad'].std(ddof=1)
for dt in DATES:
    sub=pl2[pl2.event_date==dt].copy(); sub['ai_z']=sub['ai_z_all']
    print(dt, ['%.6f'%v if isinstance(v,float) else v for v in run(sub,'ind_fe')])
