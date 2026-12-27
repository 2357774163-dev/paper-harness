"""步骤3：按回归样本口径重算宽口径 AI 暴露度（每万字，未取对数）的均值与中位数。"""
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
    return df


g4 = prep("event_study_gpt4.csv")
x = g4["ai_exposure_broad"]

print("=== 回归样本（GPT-4 主事件）N =", len(g4), "===")
print(f"mean   = {x.mean():.6f}  -> 4位小数 {x.mean():.4f}")
print(f"median = {x.median():.6f}  -> 4位小数 {x.median():.4f}")
print(f"std    = {x.std(ddof=1):.6f}  -> {x.std(ddof=1):.4f}")
print(f"min    = {x.min():.6f}  max = {x.max():.6f}")
print(f"zeros  = {(x == 0).sum()} / {len(x)}")

# 与论文表1核对
tab = pd.read_csv(PROC / "table_descriptive.csv", index_col=0)
row = tab.loc["AI暴露度-宽口径(每万字)"]
print("\n=== 论文表1（table_descriptive.csv）===")
print(row.to_string())
print("\n核对：mean 差 =", abs(x.mean() - row["mean"]), " median 差 =", abs(x.median() - row["50%"]))

# 也检查 ChatGPT 事件样本是否一致
cg = prep("event_study_chatgpt.csv")
print("\nChatGPT 事件样本 N =", len(cg),
      f"mean={cg['ai_exposure_broad'].mean():.4f} median={cg['ai_exposure_broad'].median():.4f}")
