"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。

输出：
  data/processed/table_descriptive.csv
  data/processed/table_correlation.csv
  data/processed/ar_path_by_group.csv
  paper/figures/fig_ar_path_gpt4.png
  paper/figures/fig_ar_path_chatgpt.png
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
FIG = ROOT / "paper" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Songti SC", "Heiti TC", "PingFang SC", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def ar_path(daily, idx, df, event_date, title, out_png):
    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
    event_pos = int(np.where(cal["date"] >= pd.Timestamp(event_date))[0][0])
    win_dates = [cal["date"].iloc[event_pos + off] for off in range(-10, 11)]
    rel = {d: off for off, d in zip(range(-10, 11), win_dates)}
    rm_map = dict(zip(cal["date"], cal["rm"]))

    d = daily[daily["symbol"].isin(df["symbol"])].copy()
    d = d.sort_values(["symbol", "date"])
    d["ret"] = d.groupby("symbol")["close"].pct_change()
    d = d[d["date"].isin(win_dates)].copy()
    d["rm"] = d["date"].map(rm_map)
    d = d.merge(df[["symbol", "alpha", "beta", "ai_broad_log"]], on="symbol", how="left")
    d["ar"] = d["ret"] - (d["alpha"] + d["beta"] * d["rm"])
    d["rel"] = d["date"].map(rel)
    med = df["ai_broad_log"].median()
    d["group"] = np.where(d["ai_broad_log"] > med, "高 AI 暴露组", "低 AI 暴露组")

    path = d.groupby(["rel", "group"])["ar"].mean().unstack().reindex(range(-10, 11))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for g in ["高 AI 暴露组", "低 AI 暴露组"]:
        if g in path.columns:
            ax.plot(path.index, path[g] * 100, marker="o", markersize=3, label=g)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="red", linestyle="--", linewidth=0.8, alpha=0.7)
    ax.set_xlabel("相对事件日（天）")
    ax.set_ylabel("平均异常收益 AR（%）")
    ax.set_title(title)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200)
    plt.close(fig)
    return path


def main():
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ai = ai[ai["status"] == "ok"].copy()
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["rm"] = idx["close"].pct_change()

    g4 = pd.read_csv(PROC / "event_study_gpt4.csv").merge(
        ai[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]], on="symbol")
    g4["ai_broad_log"] = np.log1p(g4["ai_exposure_broad"])

    cols = {
        "car_m1p1": "CAR[-1,1]", "car_m5p5": "CAR[-5,5]", "car_m10p10": "CAR[-10,10]",
        "ai_exposure": "AI暴露度-核心(每万字)", "ai_exposure_broad": "AI暴露度-宽口径(每万字)",
        "size": "规模", "turnover": "换手率", "vol": "波动率", "momentum": "动量", "beta": "Beta",
    }
    sub = g4[list(cols)].dropna()
    desc = sub.describe().T
    desc.index = [cols[i] for i in desc.index]
    desc = desc[["count", "mean", "std", "min", "50%", "max"]].round(4)
    desc.to_csv(PROC / "table_descriptive.csv", encoding="utf-8-sig")
    print("=== 描述性统计（GPT-4 事件样本）===")
    print(desc.to_string())

    corr = sub.corr().round(3)
    corr.index = [cols[i] for i in corr.index]
    corr.columns = [cols[i] for i in corr.columns]
    corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
    print("\n=== 相关系数 ===")
    print(corr.iloc[:, :4].to_string())

    path_g4 = ar_path(daily, idx, g4, "2023-03-15",
                      "GPT-4 发布前后平均异常收益：高/低 AI 暴露组",
                      FIG / "fig_ar_path_gpt4.png")
    path_g4.to_csv(PROC / "ar_path_by_group.csv", encoding="utf-8-sig")
    print("\nGPT-4 AR path:\n", (path_g4 * 100).round(2).to_string())

    cg = pd.read_csv(PROC / "event_study_chatgpt.csv").merge(
        ai[["symbol", "ai_exposure_broad"]], on="symbol")
    cg["ai_broad_log"] = np.log1p(cg["ai_exposure_broad"])
    path_cg = ar_path(daily, idx, cg, "2022-11-30",
                      "ChatGPT 发布前后平均异常收益：高/低 AI 暴露组",
                      FIG / "fig_ar_path_chatgpt.png")
    path_cg.to_csv(PROC / "ar_path_by_group_chatgpt.csv", encoding="utf-8-sig")
    print("\nChatGPT AR path:\n", (path_cg * 100).round(2).to_string())


if __name__ == "__main__":
    main()
