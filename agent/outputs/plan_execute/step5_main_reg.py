# -*- coding: utf-8 -*-
"""步骤5：GPT-4 主回归（CAR[-5,5] ~ ai_z + controls + 行业FE，HC1）+ 分组 Welch t 检验"""
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

OUT = "agent/outputs/plan_execute"

reg = pd.read_csv(f"{OUT}/reg_sample_gpt4.csv", index_col=0)
print("N =", len(reg))

CONTROLS = ["size", "turn", "vol", "mom", "beta"]

# ---------- 1. 主回归 ----------
X = reg[["ai_z"] + CONTROLS].astype(float).copy()
dummies = pd.get_dummies(reg["ind_fe"], prefix="ind", drop_first=True).astype(float)
X = pd.concat([X, dummies], axis=1)
X = sm.add_constant(X)
y = reg["car_m5p5"].astype(float)

model = sm.OLS(y, X).fit(cov_type="HC1")
res = {
    "n": int(model.nobs),
    "coef": float(model.params["ai_z"]),
    "se": float(model.bse["ai_z"]),
    "t": float(model.tvalues["ai_z"]),
    "p": float(model.pvalues["ai_z"]),
    "r2": float(model.rsquared),
}
print("\n=== GPT-4 主回归 ===")
print("N=%d coef=%.6f se=%.6f t=%.4f p=%.6f R2=%.6f"
      % (res["n"], res["coef"], res["se"], res["t"], res["p"], res["r2"]))
print("n industry dummies:", dummies.shape[1], "| n params:", X.shape[1])

# 附：不含行业 FE 的版本（对照）
X2 = sm.add_constant(reg[["ai_z"] + CONTROLS].astype(float))
m2 = sm.OLS(y, X2).fit(cov_type="HC1")
print("no-FE: coef=%.6f se=%.6f t=%.4f p=%.6f R2=%.6f"
      % (m2.params["ai_z"], m2.bse["ai_z"], m2.tvalues["ai_z"], m2.pvalues["ai_z"], m2.rsquared))

# ---------- 2. 分组 Welch t 检验（按未标准化 log_ai 中位数） ----------
med = reg["log_ai"].median()
high = reg.loc[reg["log_ai"] > med, "car_m5p5"].astype(float)
low = reg.loc[reg["log_ai"] <= med, "car_m5p5"].astype(float)
tstat, pval = stats.ttest_ind(high, low, equal_var=False)
grp = {
    "n_high": int(high.size),
    "n_low": int(low.size),
    "high_mean": float(high.mean()),
    "low_mean": float(low.mean()),
    "diff": float(high.mean() - low.mean()),
    "t": float(tstat),
    "p": float(pval),
}
print("\n=== 分组 Welch t 检验 (median log_ai = %.6f) ===" % med)
print(grp)

# 稳健性：>= 中位数 归入高组
high2 = reg.loc[reg["log_ai"] >= med, "car_m5p5"].astype(float)
low2 = reg.loc[reg["log_ai"] < med, "car_m5p5"].astype(float)
t2, p2 = stats.ttest_ind(high2, low2, equal_var=False)
print("alt split (>=median): n_high=%d n_low=%d high=%.6f low=%.6f diff=%.6f t=%.4f p=%.6f"
      % (high2.size, low2.size, high2.mean(), low2.mean(), high2.mean() - low2.mean(), t2, p2))

with open(f"{OUT}/step5_results.json", "w") as f:
    json.dump({"gpt4_main": res, "group_ttest": grp}, f, indent=2)
print("\nsaved step5_results.json")
