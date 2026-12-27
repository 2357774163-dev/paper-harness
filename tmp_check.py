
import numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(".")
RAW, PROC = ROOT/"data"/"raw", ROOT/"data"/"processed"
CONTROLS = ["size","turnover","vol","momentum","beta"]

ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv")
ai = ai[ai["status"]=="ok"].copy()
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad","total_chars","pages"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_log"] = np.log1p(df["ai_exposure"])
df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
df["ai_z"] = (df["ai_log"]-df["ai_log"].mean())/df["ai_log"].std(ddof=1)
df["ai_broad_z"] = (df["ai_broad_log"]-df["ai_broad_log"].mean())/df["ai_broad_log"].std(ddof=1)
df = df.dropna(subset=CONTROLS+["ai_z","ai_broad_z"]).copy()
print("N regression sample (prep):", len(df))
s = df["ai_exposure_broad"]
print("broad (per 10k words, raw): mean=%.6f median=%.6f" % (s.mean(), s.median()))
print("rounded4: mean=%.4f median=%.4f" % (s.mean(), s.median()))
# also main regression sample for car_m5p5
d = df.dropna(subset=["car_m5p5"]+CONTROLS+["ai_broad_z"])
print("N main reg:", len(d))
s2 = d["ai_exposure_broad"]
print("main-reg sample: mean=%.6f median=%.6f" % (s2.mean(), s2.median()))
# descriptive table sample
cols = ["car_m1p1","car_m5p5","car_m10p10","ai_exposure","ai_exposure_broad","size","turnover","vol","momentum","beta"]
sub = df[cols].dropna()
print("N descriptive:", len(sub))
print("desc sample: mean=%.6f median=%.6f" % (sub["ai_exposure_broad"].mean(), sub["ai_exposure_broad"].median()))
