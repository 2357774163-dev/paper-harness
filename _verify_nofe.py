
import numpy as np, pandas as pd, statsmodels.api as sm
from pathlib import Path
ROOT = Path(".")
RAW, PROC = ROOT/"data"/"raw", ROOT/"data"/"processed"
CONTROLS = ["size","turnover","vol","momentum","beta"]
def zscore(s): return (s-s.mean())/s.std(ddof=1)
ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad","total_chars","pages"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
df["ai_broad_z"] = zscore(df["ai_broad_log"])
df = df.dropna(subset=CONTROLS+["ai_broad_z"]).copy()
d = df.dropna(subset=["car_m5p5"]+CONTROLS+["ai_broad_z"]).copy()
X = sm.add_constant(d[["ai_broad_z"]+CONTROLS].reset_index(drop=True))
m = sm.OLS(d["car_m5p5"].reset_index(drop=True), X).fit(cov_type="HC1")
print("N =", int(m.nobs), "R2 =", round(m.rsquared,4))
print("coef = %.6f  se = %.6f  t = %.4f  p = %.6g" % (m.params["ai_broad_z"], m.bse["ai_broad_z"], m.tvalues["ai_broad_z"], m.pvalues["ai_broad_z"]))
print("rounded: coef %.4f, t %.2f, p %.3f" % (m.params["ai_broad_z"], m.tvalues["ai_broad_z"], m.pvalues["ai_broad_z"]))
