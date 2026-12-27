
import numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(".")
PROC = ROOT/"data"/"processed"; RAW = ROOT/"data"/"raw"
CONTROLS = ["size","turnover","vol","momentum","beta"]
ev = pd.read_csv(PROC/"event_study_gpt4.csv")
ai = pd.read_csv(PROC/"ai_exposure.csv"); ai = ai[ai["status"]=="ok"]
ind = pd.read_csv(RAW/"industry_map.csv")
df = ev.merge(ai[["symbol","ai_exposure","ai_exposure_broad"]], on="symbol", how="inner").merge(ind, on="symbol", how="left")
df["industry"]=df["industry"].fillna("未知")
df["ai_broad_log"]=np.log1p(df["ai_exposure_broad"])
df["ai_log"]=np.log1p(df["ai_exposure"])
df["ai_broad_z"]=(df["ai_broad_log"]-df["ai_broad_log"].mean())/df["ai_broad_log"].std(ddof=1)
df["ai_z"]=(df["ai_log"]-df["ai_log"].mean())/df["ai_log"].std(ddof=1)
df=df.dropna(subset=CONTROLS+["ai_z","ai_broad_z","car_m5p5"]).copy()
print("N =", len(df))
print("sd(ai_broad_log) =", df["ai_broad_log"].std(ddof=1))
print("sd(ai_log) =", df["ai_log"].std(ddof=1))
print("mean/sd car_m5p5 =", df["car_m5p5"].mean(), df["car_m5p5"].std(ddof=1))
print("mean/sd car_m10p10 =", df["car_m10p10"].mean(), df["car_m10p10"].std(ddof=1))
print("mean/sd car_m1p1 =", df["car_m1p1"].mean(), df["car_m1p1"].std(ddof=1))
# 1 SD effect
for c,lab in [(0.021549968192851383,"M1 broad FE m5p5"),(0.02723591844295347,"M2 broad noFE m5p5"),
              (0.03423825103681076,"M4 broad FE m10p10"),(0.02316559768767555,"M5 core FE m5p5"),
              (0.002499932894974625,"M3 broad FE m1p1")]:
    print(lab, "coef=%.4f"%c, "1SD effect=%.4f (%.2f pp)"%(c, c*100))
# 1 SD of CAR
print("1 SD of CAR[-5,5] =", df["car_m5p5"].std(ddof=1))
print("effect as share of CAR sd:", 0.021549968192851383/df["car_m5p5"].std(ddof=1))
# group means
med = df["ai_broad_log"].median()
hi = df[df["ai_broad_log"]>med]["car_m5p5"]; lo = df[df["ai_broad_log"]<=med]["car_m5p5"]
print("high mean %.4f (n=%d), low mean %.4f (n=%d), diff %.4f"%(hi.mean(),len(hi),lo.mean(),len(lo),hi.mean()-lo.mean()))
# IQR effect
q = df["ai_broad_log"].quantile([0.25,0.75])
print("IQR of ai_broad_log =", q.iloc[1]-q.iloc[0], "-> effect", 0.021549968192851383*(q.iloc[1]-q.iloc[0]))
# raw (non-z) coefficient: coef_z / sd
print("raw coef per unit log1p broad =", 0.021549968192851383/df["ai_broad_log"].std(ddof=1))
