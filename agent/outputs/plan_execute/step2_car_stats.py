"""步骤2：复现回归样本，计算 CAR[-5,5] 均值与标准差，并与论文口径核对。"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]


def zscore(s):
    return (s - s.mean()) / s.std(ddof=1)


def prep(event_csv):
    ev = pd.read_csv(PROC / event_csv)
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
    return df


g4 = prep("event_study_gpt4.csv")
print("prep 后样本 N =", len(g4))
print("car_m5p5 缺失数 =", g4["car_m5p5"].isna().sum())

# 主回归 M1 口径：dropna(dep + CONTROLS + key)
d = g4.dropna(subset=["car_m5p5"] + CONTROLS + ["ai_broad_z"]).copy()
print("主回归 M1 样本 N =", len(d))

s = d["car_m5p5"]
print("\n=== 回归样本 CAR[-5,5] ===")
print(f"N        = {len(s)}")
print(f"mean     = {s.mean():.6f}  -> 4位: {s.mean():.4f}")
print(f"std(ddof=1) = {s.std(ddof=1):.6f}  -> 4位: {s.std(ddof=1):.4f}")
print(f"std(ddof=0) = {s.std(ddof=0):.6f}")
print(f"min={s.min():.4f} p25={s.quantile(.25):.4f} median={s.median():.4f} p75={s.quantile(.75):.4f} max={s.max():.4f}")

# 描述性统计表口径（05 脚本：g4[cols].dropna()）
cols = ["car_m1p1", "car_m5p5", "car_m10p10", "ai_exposure", "ai_exposure_broad",
        "size", "turnover", "vol", "momentum", "beta"]
sub = g4[cols].dropna()
print("\n=== 描述性统计表口径 (05脚本) N =", len(sub), "===")
print(f"mean={sub['car_m5p5'].mean():.4f}  std={sub['car_m5p5'].std(ddof=1):.4f}")

# 与已保存的 table_descriptive.csv 核对
td = pd.read_csv(PROC / "table_descriptive.csv", index_col=0)
print("\n=== table_descriptive.csv 中 CAR[-5,5] 行 ===")
print(td.loc["CAR[-5,5]"].to_string())

# 与论文正文/表格中的数字核对
print("\n=== 论文中出现的 CAR[-5,5] 描述性统计 ===")
