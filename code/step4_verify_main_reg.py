"""步骤 4：独立重跑主回归（GPT-4 事件，含控制变量与行业 FE），提取 N 并与论文/已存结果对照。"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]


def zscore(s):
    return (s - s.mean()) / s.std(ddof=1)


ev = pd.read_csv(PROC / "event_study_gpt4.csv")
ai = pd.read_csv(PROC / "ai_exposure.csv")
ai = ai[ai["status"] == "ok"].copy()
ind = pd.read_csv(RAW / "industry_map.csv")

df = ev.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
df = df.merge(ind, on="symbol", how="left")
df["industry"] = df["industry"].fillna("未知")
df["ai_broad_z"] = zscore(np.log1p(df["ai_exposure_broad"]))
df["ai_z"] = zscore(np.log1p(df["ai_exposure"]))
df = df.dropna(subset=CONTROLS + ["ai_z", "ai_broad_z"]).copy()
top = df["industry"].value_counts()
top = top[top >= 5].index.tolist()
df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")

d = df.dropna(subset=["car_m5p5"] + CONTROLS + ["ai_broad_z"]).copy()
X = d[["ai_broad_z"] + CONTROLS].reset_index(drop=True)
dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
X = sm.add_constant(pd.concat([X, dums], axis=1))
m = sm.OLS(d["car_m5p5"].reset_index(drop=True), X).fit(cov_type="HC1")

print("=== 重跑主回归 M1_baseline_FE_m5p5 ===")
print("N (nobs) =", int(m.nobs))
print("df_model =", int(m.df_model), " df_resid =", int(m.df_resid))
print("R2 = %.4f  AdjR2 = %.4f" % (m.rsquared, m.rsquared_adj))
print("ai_broad_z: coef=%.5f se=%.6f t=%.3f p=%.4f" % (
    m.params["ai_broad_z"], m.bse["ai_broad_z"], m.tvalues["ai_broad_z"], m.pvalues["ai_broad_z"]))

# 与已保存结果对照
res = pd.read_csv(PROC / "regression_results.csv")
row = res[res["spec"] == "M1_baseline_FE_m5p5"].iloc[0]
print("\n=== regression_results.csv 中 M1_baseline_FE_m5p5 ===")
print(row.to_dict())

# 论文表格中的 N
txt = (ROOT / "paper" / "论文.md").read_text(encoding="utf-8").splitlines()
print("\n=== 论文表 2 附近（含 N 的行）===")
for i, line in enumerate(txt, 1):
    if "296" in line or ("表 2" in line):
        print(i, line[:200])
