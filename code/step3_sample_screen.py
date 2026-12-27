"""步骤3：复现主回归（GPT-4 事件，含控制变量与行业 FE）的样本筛选，逐步记录样本量。"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]

log = []
def rec(step, n, note=""):
    log.append((step, n, note))
    print(f"{step:<52} N={n:<6} {note}")

ev = pd.read_csv(PROC / "event_study_gpt4.csv")
rec("0. event_study_gpt4.csv 原始行数", len(ev), f"列数={ev.shape[1]}")
print("   列名:", list(ev.columns))

# 事件窗口 / CAR 有效性
if "car_m5p5" in ev.columns:
    rec("1. car_m5p5 非缺失", int(ev["car_m5p5"].notna().sum()))
if "n_ret_est" in ev.columns:
    rec("   (参考) 估计窗口有效观测>=120", int((ev["n_ret_est"] >= 120).sum()))

ai = pd.read_csv(PROC / "ai_exposure.csv")
rec("2. ai_exposure.csv 原始行数", len(ai), f"status 分布={ai['status'].value_counts().to_dict()}")
ai_ok = ai[ai["status"] == "ok"].copy()
rec("3. ai_exposure status=='ok'", len(ai_ok))

ind = pd.read_csv(RAW / "industry_map.csv")
rec("4. industry_map.csv 行数", len(ind))

df = ev.merge(ai_ok[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]],
              on="symbol", how="inner")
rec("5. 事件样本 ∩ ai_exposure(ok) 内连接", len(df))

df = df.merge(ind, on="symbol", how="left")
rec("6. 左连接 industry_map", len(df), f"行业缺失={int(df['industry'].isna().sum())}")
df["industry"] = df["industry"].fillna("未知")

df["ai_log"] = np.log1p(df["ai_exposure"])
df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
df["ai_z"] = (df["ai_log"] - df["ai_log"].mean()) / df["ai_log"].std(ddof=1)
df["ai_broad_z"] = (df["ai_broad_log"] - df["ai_broad_log"].mean()) / df["ai_broad_log"].std(ddof=1)

need = CONTROLS + ["ai_z", "ai_broad_z"]
miss = df[need].isna().sum()
print("   缺失统计:", miss.to_dict())
rec("7. dropna(controls + ai_z + ai_broad_z)", int(df.dropna(subset=need).shape[0]))
df = df.dropna(subset=need).copy()

# 行业 FE 分组：观测数>=5 单独成组，其余归"其他"
top = df["industry"].value_counts()
top = top[top >= 5].index.tolist()
df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
rec("8. 行业 FE 分组后（>=5 单独，其余'其他'）", len(df),
    f"独立行业组数={len(top)}, 其他组观测={int((df['ind_grp']=='其他').sum())}")
print("   行业组分布:", df["ind_grp"].value_counts().to_dict())

# fit() 中再次 dropna(dep + controls + key)
d = df.dropna(subset=["car_m5p5"] + CONTROLS + ["ai_broad_z"]).copy()
rec("9. 主回归最终样本（dep=car_m5p5, key=ai_broad_z）", len(d))

# 设计矩阵列数（含常数项与行业虚拟变量）
dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float)
rec("10. 设计矩阵列数（key+5控制+行业虚拟+常数）", 1 + 1 + len(CONTROLS) + dums.shape[1],
    f"行业虚拟变量数={dums.shape[1]}")

# 与已保存结果对照
res = pd.read_csv(PROC / "regression_results.csv")
row = res[res["spec"] == "M1_baseline_FE_m5p5"].iloc[0]
print("\n--- 与 regression_results.csv 对照 ---")
print(f"M1_baseline_FE_m5p5: n={int(row['n'])}, coef={row['coef']:.5f}, se={row['se']:.6f}, "
      f"t={row['t']:.3f}, p={row['p']:.4f}, r2={row['r2']:.4f}")
print(f"复现样本量 = {len(d)}；一致 = {len(d) == int(row['n'])}")

pd.DataFrame(log, columns=["step", "n", "note"]).to_csv(
    PROC / "step3_sample_screen.csv", index=False, encoding="utf-8-sig")
print("\n已保存 data/processed/step3_sample_screen.csv")
