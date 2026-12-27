
import numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(".")
PROC = ROOT/"data"/"processed"; RAW = ROOT/"data"/"raw"
ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad","total_chars","pages"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"]=df["industry"].fillna("未知")
CONTROLS=["size","turnover","vol","momentum","beta"]
df["ai_log"]=np.log1p(df["ai_exposure"]); df["ai_broad_log"]=np.log1p(df["ai_exposure_broad"])
df=df.dropna(subset=CONTROLS+["ai_log","ai_broad_log"]).copy()
print("N =", len(df))
core = df["ai_exposure"]
print("core: mean %.4f sd %.4f min %.4f median %.4f max %.4f" % (core.mean(), core.std(ddof=1), core.min(), core.median(), core.max()))
print("share core==0: %.4f  count=%d / %d" % ((core==0).mean(), (core==0).sum(), len(core)))
print("share core>0: %.4f count=%d" % ((core>0).mean(), (core>0).sum()))
print("core>0 subsample: mean %.4f median %.4f max %.4f" % (core[core>0].mean(), core[core>0].median(), core[core>0].max()))
print("core quantiles:", np.round(core.quantile([.25,.5,.6,.75,.9,.95,.99]).values,4))
print("broad: mean %.4f median %.4f share==0 %.4f" % (df["ai_exposure_broad"].mean(), df["ai_exposure_broad"].median(), (df["ai_exposure_broad"]==0).mean()))
# log1p + z
z = (df["ai_log"]-df["ai_log"].mean())/df["ai_log"].std(ddof=1)
print("ai_log: mean %.4f sd %.4f min %.4f median %.4f max %.4f" % (df["ai_log"].mean(), df["ai_log"].std(ddof=1), df["ai_log"].min(), df["ai_log"].median(), df["ai_log"].max()))
print("ai_z: mean %.4f sd %.4f min %.4f median %.4f max %.4f" % (z.mean(), z.std(ddof=1), z.min(), z.median(), z.max()))
print("ai_z share==0: %.4f" % (z==0).mean())
print("ai_z at core==0 value: %.4f" % z[core==0].iloc[0])
print("ai_z at core>0: min %.4f max %.4f" % (z[core>0].min(), z[core>0].max()))
# correlation
print("corr(core, ai_z) = %.4f" % np.corrcoef(core, z)[0,1])
print("corr(broad, ai_broad_z) = %.4f" % np.corrcoef(df["ai_exposure_broad"], (df["ai_broad_log"]-df["ai_broad_log"].mean())/df["ai_broad_log"].std(ddof=1))[0,1])
print("corr(core, broad) = %.4f" % np.corrcoef(core, df["ai_exposure_broad"])[0,1])
# regression core
import statsmodels.api as sm
d = df.dropna(subset=["car_m5p5"]+CONTROLS+["ai_log"]).copy()
d["ai_z"]=z.loc[d.index]
top = d["industry"].value_counts(); top=top[top>=5].index.tolist()
d["ind_grp"]=np.where(d["industry"].isin(top), d["industry"], "其他")
X = d[["ai_z"]+CONTROLS].reset_index(drop=True)
dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
X = sm.add_constant(pd.concat([X,dums],axis=1))
m = sm.OLS(d["car_m5p5"].reset_index(drop=True), X).fit(cov_type="HC1")
print("core reg: coef %.4f se %.4f t %.2f p %.4f N %d R2 %.3f" % (m.params["ai_z"], m.bse["ai_z"], m.tvalues["ai_z"], m.pvalues["ai_z"], m.nobs, m.rsquared))
# also raw core (no log) regression for comparison
d["core_z"]=(d["ai_exposure"]-d["ai_exposure"].mean())/d["ai_exposure"].std(ddof=1)
X2 = sm.add_constant(pd.concat([d[["core_z"]+CONTROLS].reset_index(drop=True), dums],axis=1))
m2 = sm.OLS(d["car_m5p5"].reset_index(drop=True), X2).fit(cov_type="HC1")
print("raw core z reg: coef %.4f t %.2f p %.4f" % (m2.params["core_z"], m2.tvalues["core_z"], m2.pvalues["core_z"]))
# group means by core==0 vs >0
g0 = d[d["ai_exposure"]==0]["car_m5p5"]; g1 = d[d["ai_exposure"]>0]["car_m5p5"]
print("CAR mean core==0: %.4f (N=%d); core>0: %.4f (N=%d); diff %.4f" % (g0.mean(), len(g0), g1.mean(), len(g1), g1.mean()-g0.mean()))
from scipy import stats
t,p = stats.ttest_ind(g1,g0,equal_var=False); print("welch t %.2f p %.4f" % (t,p))
