"""步骤2：复现回归样本筛选，核对宽口径 AI 暴露度（每万字，未取对数）的均值与中位数。"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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
print("=== 回归样本（GPT-4 主事件）===")
print("N =", len(g4))
print("ai_exposure_broad 是否含缺失:", g4["ai_exposure_broad"].isna().sum())
print("ai_exposure_broad 是否含负值:", (g4["ai_exposure_broad"] < 0).sum())

x = g4["ai_exposure_broad"]
print("\n--- 宽口径 AI 暴露度（每万字，未取对数）---")
print(f"mean   = {x.mean():.6f}  -> 4位小数 {x.mean():.4f}")
print(f"median = {x.median():.6f}  -> 4位小数 {x.median():.4f}")
print(f"std    = {x.std(ddof=1):.6f}")
print(f"min    = {x.min():.6f}, max = {x.max():.6f}")
print(f"n_zero = {(x == 0).sum()}")

# 与论文表1核对
tab = pd.read_csv(PROC / "table_descriptive.csv", index_col=0)
row = tab.loc["AI暴露度-宽口径(每万字)"]
print("\n--- 论文 table_descriptive.csv 对应行 ---")
print(row.to_string())

# 主回归 M1 实际使用的样本（再按 car_m5p5 非缺失筛一次）
d = g4.dropna(subset=["car_m5p5"] + CONTROLS + ["ai_broad_z"])
print("\n--- 主回归 M1 实际样本 ---")
print("N =", len(d))
print(f"mean   = {d['ai_exposure_broad'].mean():.4f}")
print(f"median = {d['ai_exposure_broad'].median():.4f}")

# 分组 t 检验样本
sub = g4.dropna(subset=["car_m5p5"])
print("\n--- 分组 t 检验样本 ---")
print("N =", len(sub), "| 高暴露组 N =", (sub["ai_broad_log"] > sub["ai_broad_log"].median()).sum())
