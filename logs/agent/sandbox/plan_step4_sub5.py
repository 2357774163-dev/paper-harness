import numpy as np, pandas as pd, statsmodels.api as sm
OUT='agent/outputs/plan_execute/'
df=pd.read_csv(OUT+'panel_gpt4.csv')
CTRL=['size','turnover_mean','vol','momentum','beta']
d=df.dropna(subset=['car_m5p5','ai_z']+CTRL+['ind_fe']).copy()
X=pd.concat([d[['ai_z']+CTRL].astype(float),
             pd.get_dummies(d['ind_fe'],prefix='ind',drop_first=True).astype(float)],axis=1)
X=sm.add_constant(X)
m=sm.OLS(d['car_m5p5'].astype(float),X).fit(cov_type='HC1')
print('R2 (with const, FE dummies):', m.rsquared)
# 无常数版本
X2=X.drop(columns='const')
m2=sm.OLS(d['car_m5p5'].astype(float),X2).fit(cov_type='HC1')
print('R2 no const:', m2.rsquared, 'coef ai_z', m2.params['ai_z'], 'se', m2.bse['ai_z'])
# 用全部行业虚拟变量(不drop_first) + 无常数
X3=pd.concat([d[['ai_z']+CTRL].astype(float),
              pd.get_dummies(d['ind_fe'],prefix='ind').astype(float)],axis=1)
m3=sm.OLS(d['car_m5p5'].astype(float),X3).fit(cov_type='HC1')
print('R2 full dummies no const:', m3.rsquared, 'coef', m3.params['ai_z'], 'se', m3.bse['ai_z'], 't', m3.tvalues['ai_z'], 'p', m3.pvalues['ai_z'])
# 调整R2
print('adj R2:', m.rsquared_adj)
