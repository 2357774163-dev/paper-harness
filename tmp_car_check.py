
import numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(".")
RAW, PROC = ROOT/"data"/"raw", ROOT/"data"/"processed"
CONTROLS = ["size","turnover","vol","momentum","beta"]

ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad","total_chars","pages"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_log"] = np.log1p(df["ai_exposure"]); df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
z = lambda s: (s-s.mean())/s.std(ddof=1)
df["ai_z"] = z(df["ai_log"]); df["ai_broad_z"] = z(df["ai_broad_log"])
df = df.dropna(subset=CONTROLS+["ai_z","ai_broad_z"]).copy()
print("regression sample N =", len(df))
s = df["car_m5p5"]
print("N non-missing car_m5p5 =", s.notna().sum())
print("mean = %.6f  std(ddof=1) = %.6f  std(ddof=0) = %.6f" % (s.mean(), s.std(ddof=1), s.std(ddof=0)))
print("rounded4: mean=%.4f std=%.4f" % (s.mean(), s.std(ddof=1)))
print("in percent: mean=%.4f%% std=%.4f%%" % (s.mean()*100, s.std(ddof=1)*100))
# also full event_study file (before regression filters)
print("full event file N =", len(ev), "mean=%.4f std=%.4f" % (ev["car_m5p5"].mean(), ev["car_m5p5"].std(ddof=1)))
