"""独立复现：ChatGPT 事件（2022-11-30）CAR[-10,10] 含行业固定效应的系数与 p 值。

口径与 code/04_regression.py 的 C3_FE_m10p10 一致：
  CAR[-10,10] ~ ai_broad_z + size + turnover + vol + momentum + beta + 行业FE
  HC1 稳健标准误；行业 FE：观测数>=5 的行业单独成组，其余归入"其他"
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from pathlib import Path

ROOT = Path(".")
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]


def zscore(s):
    return (s - s.mean()) / s.std(ddof=1)


ev = pd.read_csv(PROC / "event_study_chatgpt.csv")
ai = pd.read_csv(PROC / "ai_exposure.csv")
ai = ai[ai["status"] == "ok"].copy()
ind = pd.read_csv(RAW / "industry_map.csv")

df = ev.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]],
              on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_log"] = np.log1p(df["ai_exposure"])
df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
df["ai_z"] = zscore(df["ai_log"])
df["ai_broad_z"] = zscore(df["ai_broad_log"])
df = df.dropna(subset=CONTROLS + ["ai_z", "ai_broad_z"]).copy()
top = df["industry"].value_counts()
top = top[top >= 5].index.tolist()
df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")

d = df.dropna(subset=["car_m10p10"] + CONTROLS + ["ai_broad_z"]).copy()
X = d[["ai_broad_z"] + CONTROLS].reset_index(drop=True)
dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
X = pd.concat([X, dums], axis=1)
X = sm.add_constant(X)
m = sm.OLS(d["car_m10p10"].reset_index(drop=True), X).fit(cov_type="HC1")

coef = m.params["ai_broad_z"]; se = m.bse["ai_broad_z"]
t = m.tvalues["ai_broad_z"]; p = m.pvalues["ai_broad_z"]
print("=== ChatGPT 事件 CAR[-10,10] 含行业FE (C3_FE_m10p10) ===")
print(f"N = {int(m.nobs)}   R2 = {m.rsquared:.4f}")
print(f"coef = {coef:.6f}   se = {se:.6f}   t = {t:.4f}   p = {p:.6f}")
print(f"论文口径(4位小数): coef = {coef:.4f} ; se = {se:.4f} ; t = {t:.2f} ; p = {p:.3f}")

# 交叉核对 regression_results.csv 中的 C3_FE_m10p10 行
rr = pd.read_csv(PROC / "regression_results.csv")
row = rr[rr["spec"] == "C3_FE_m10p10"].iloc[0]
print("\n--- regression_results.csv 中 C3_FE_m10p10 ---")
print(f"n={int(row['n'])} r2={row['r2']:.4f} coef={row['coef']:.6f} se={row['se']:.6f} "
      f"t={row['t']:.4f} p={row['p']:.6f}")
print("与独立复现一致:",
      np.isclose(row["coef"], coef) and np.isclose(row["p"], p) and int(row["n"]) == int(m.nobs))
