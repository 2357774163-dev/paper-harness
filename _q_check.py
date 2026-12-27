
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats
from pathlib import Path
ROOT = Path(".")
RAW, PROC = ROOT/"data"/"raw", ROOT/"data"/"processed"
CONTROLS = ["size","turnover","vol","momentum","beta"]
def zscore(s): return (s-s.mean())/s.std(ddof=1)
ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad"]], on="symbol", how="inner").merge(ind, on="symbol", how="left")
df["industry"]=df["industry"].fillna("未知")
df["ai_broad_log"]=np.log1p(df["ai_exposure_broad"]); df["ai_broad_z"]=zscore(df["ai_broad_log"])
df["ai_log"]=np.log1p(df["ai_exposure"]); df["ai_z"]=zscore(df["ai_log"])
df=df.dropna(subset=CONTROLS+["ai_z","ai_broad_z"]).copy()
top=df["industry"].value_counts(); top=top[top>=5].index.tolist()
df["ind_grp"]=np.where(df["industry"].isin(top), df["industry"], "其他")
def fit(d, dep, key="ai_broad_z", fe=True):
    d=d.dropna(subset=[dep]+CONTROLS+[key]).copy()
    X=d[[key]+CONTROLS].reset_index(drop=True)
    if fe:
        dums=pd.get_dummies(d["ind_grp"],prefix="ind",drop_first=True,dtype=float).reset_index(drop=True)
        X=pd.concat([X,dums],axis=1)
    X=sm.add_constant(X)
    m=sm.OLS(d[dep].reset_index(drop=True),X).fit(cov_type="HC1")
    return m.nobs, m.rsquared, m.params[key], m.bse[key], m.tvalues[key], m.pvalues[key]
for lab,dep,key,fe in [("M1 CAR[-5,5] FE","car_m5p5","ai_broad_z",True),
                       ("M2 CAR[-5,5] noFE","car_m5p5","ai_broad_z",False),
                       ("M3 CAR[-1,1] FE","car_m1p1","ai_broad_z",True),
                       ("M4 CAR[-10,10] FE","car_m10p10","ai_broad_z",True),
                       ("M5 CAR[-5,5] core FE","car_m5p5","ai_z",True)]:
    n,r2,b,se,t,p = fit(df,dep,key,fe)
    print(f"{lab}: N={n} R2={r2:.3f} coef={b:.4f} se={se:.4f} t={t:.2f} p={p:.4f}")
sub=df.dropna(subset=["car_m5p5"]).copy()
med=sub["ai_broad_log"].median()
hi=sub[sub["ai_broad_log"]>med]["car_m5p5"]; lo=sub[sub["ai_broad_log"]<=med]["car_m5p5"]
t,p=stats.ttest_ind(hi,lo,equal_var=False)
print(f"high N={len(hi)} mean={hi.mean()*100:.2f}%  low N={len(lo)} mean={lo.mean()*100:.2f}%  diff={(hi.mean()-lo.mean())*100:.2f}pp t={t:.2f} p={p:.4f}")
