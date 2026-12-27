
import numpy as np, pandas as pd, statsmodels.api as sm
from pathlib import Path
ROOT = Path(".")
RAW, PROC = ROOT/"data"/"raw", ROOT/"data"/"processed"
CONTROLS = ["size","turnover","vol","momentum","beta"]
def zscore(s): return (s-s.mean())/s.std(ddof=1)
ev = pd.read_csv(PROC/"event_study_chatgpt.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad","total_chars","pages"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_log"] = np.log1p(df["ai_exposure"]); df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
df["ai_z"] = zscore(df["ai_log"]); df["ai_broad_z"] = zscore(df["ai_broad_log"])
df = df.dropna(subset=CONTROLS+["ai_z","ai_broad_z"]).copy()
top = df["industry"].value_counts(); top = top[top>=5].index.tolist()
df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
d = df.dropna(subset=["car_m5p5"]+CONTROLS+["ai_broad_z"]).copy()
X = d[["ai_broad_z"]+CONTROLS].reset_index(drop=True)
dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
X = pd.concat([X, dums], axis=1); X = sm.add_constant(X)
m = sm.OLS(d["car_m5p5"].reset_index(drop=True), X).fit(cov_type="HC1")
print("N =", int(m.nobs), "R2 =", round(m.rsquared,4))
print("coef = %.6f  se = %.6f  t = %.4f  p = %.6f" % (m.params["ai_broad_z"], m.bse["ai_broad_z"], m.tvalues["ai_broad_z"], m.pvalues["ai_broad_z"]))
print("coef rounded 4dp: %.4f ; t 2dp: %.2f ; p 3dp: %.3f" % (m.params["ai_broad_z"], m.tvalues["ai_broad_z"], m.pvalues["ai_broad_z"]))
