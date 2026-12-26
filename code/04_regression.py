"""04 横截面回归与稳健性检验（主事件：GPT-4 发布 2023-03-15）。

主回归：CAR_i = a + b * AIExposure_i + controls + industry FE + e
对比事件：ChatGPT 发布 2022-11-30
稳健性：不同事件窗口、核心口径暴露度、安慰剂事件日、分组 t 检验。
输出：data/processed/regression_results.csv / regression_summary.txt
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]


def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddof=1)


def prep(event_csv: str) -> pd.DataFrame:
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
    # 行业固定效应：观测数 >= 5 的行业单独成组，其余归入“其他”
    top = df["industry"].value_counts()
    top = top[top >= 5].index.tolist()
    df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
    return df


def fit(df: pd.DataFrame, dep: str, key: str = "ai_broad_z", fe: bool = True):
    d = df.dropna(subset=[dep] + CONTROLS + [key]).copy()
    X = d[[key] + CONTROLS].reset_index(drop=True)
    if fe:
        dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
        X = pd.concat([X, dums], axis=1)
    X = sm.add_constant(X)
    m = sm.OLS(d[dep].reset_index(drop=True), X).fit(cov_type="HC1")
    out = {
        "dep": dep, "key": key, "fe": fe, "n": int(m.nobs), "r2": m.rsquared,
        "coef": m.params[key], "se": m.bse[key], "t": m.tvalues[key], "p": m.pvalues[key],
    }
    return out, m


def main():
    g4 = prep("event_study_gpt4.csv")
    cg = prep("event_study_chatgpt.csv")
    print(f"GPT-4 sample N={len(g4)}; ChatGPT sample N={len(cg)}")

    rows, texts = [], []

    def add(data, label, dep, key="ai_broad_z", fe=True):
        out, model = fit(data, dep, key=key, fe=fe)
        out["spec"] = label
        rows.append(out)
        texts.append(f"\n=== {label} | dep={dep} | key={key} | FE={fe} | N={out['n']} | R2={out['r2']:.3f} ===\n")
        texts.append(str(model.summary()))

    # ---------- 主事件：GPT-4 发布（2023-03-15）----------
    add(g4, "M1_baseline_FE_m5p5", "car_m5p5", fe=True)
    add(g4, "M2_noFE_m5p5", "car_m5p5", fe=False)
    add(g4, "M3_FE_m1p1", "car_m1p1", fe=True)
    add(g4, "M4_FE_m10p10", "car_m10p10", fe=True)
    add(g4, "M5_FE_core_measure", "car_m5p5", key="ai_z", fe=True)

    # 分组 t 检验（GPT-4 事件，按宽口径暴露度中位数分组）
    sub = g4.dropna(subset=["car_m5p5"]).copy()
    med = sub["ai_broad_log"].median()
    high = sub[sub["ai_broad_log"] > med]["car_m5p5"]
    low = sub[sub["ai_broad_log"] <= med]["car_m5p5"]
    t, p = stats.ttest_ind(high, low, equal_var=False)
    texts.append(
        f"\n=== 分组 t 检验（GPT-4 事件 CAR[-5,5]，按宽口径 AI 暴露度中位数分组）===\n"
        f"高暴露组 N={len(high)}, mean={high.mean():.4f}\n"
        f"低暴露组 N={len(low)}, mean={low.mean():.4f}\n"
        f"差异={high.mean()-low.mean():.4f}, t={t:.3f}, p={p:.4f}\n"
    )
    rows.append({"spec": "M6_group_ttest_m5p5", "dep": "car_m5p5", "key": "ai_broad_z", "fe": False,
                 "n": len(sub), "coef": high.mean() - low.mean(), "t": t, "p": p})

    # ---------- 进一步分析：行业/规模异质性 ----------
    tech_kw = "电子|通信|计算机|传媒|仪器|软件|互联网"
    g4["tech"] = g4["industry"].str.contains(tech_kw, na=False)
    for name, sub in [
        ("H1_tech_industry", g4[g4["tech"]]),
        ("H2_nontech_industry", g4[~g4["tech"]]),
        ("H3_big_firms", g4[g4["size"] > g4["size"].median()]),
        ("H4_small_firms", g4[g4["size"] <= g4["size"].median()]),
    ]:
        out, model = fit(sub, "car_m5p5", key="ai_broad_z", fe=False)
        out["spec"] = name
        rows.append(out)
        texts.append(f"\n=== {name} | N={out['n']} | coef={out['coef']:.4f} t={out['t']:.2f} p={out['p']:.4f} ===\n")
        texts.append(str(model.summary()))

    # ---------- 对比事件：ChatGPT 发布（2022-11-30）----------
    add(cg, "C1_FE_m5p5", "car_m5p5", fe=True)
    add(cg, "C2_noFE_m5p5", "car_m5p5", fe=False)
    add(cg, "C3_FE_m10p10", "car_m10p10", fe=True)

    # ---------- 安慰剂事件日（含行业 FE）----------
    plac = pd.read_csv(PROC / "event_study_placebo.csv")
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ai = ai[ai["status"] == "ok"].copy()
    ind = pd.read_csv(RAW / "industry_map.csv")
    plac = plac.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
    plac = plac.merge(ind, on="symbol", how="left")
    plac["industry"] = plac["industry"].fillna("未知")
    plac["ai_broad_log"] = np.log1p(plac["ai_exposure_broad"])
    plac["ai_broad_z"] = plac.groupby("event")["ai_broad_log"].transform(zscore)
    plac = plac.dropna(subset=CONTROLS + ["ai_broad_z"]).copy()
    top = plac["industry"].value_counts()
    top = top[top >= 5].index.tolist()
    plac["ind_grp"] = np.where(plac["industry"].isin(top), plac["industry"], "其他")
    for ev_name, g in plac.groupby("event"):
        out, model = fit(g, "car_m5p5", key="ai_broad_z", fe=True)
        out["spec"] = f"P_{ev_name}"
        rows.append(out)
        texts.append(f"\n=== 安慰剂 {ev_name} | N={out['n']} | coef={out['coef']:.4f} t={out['t']:.2f} p={out['p']:.4f} ===\n")
        texts.append(str(model.summary()))

    res = pd.DataFrame(rows)
    res.to_csv(PROC / "regression_results.csv", index=False, encoding="utf-8-sig")
    with open(PROC / "regression_summary.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(texts))

    print("\n--- 回归结果摘要 ---")
    cols = ["spec", "dep", "key", "fe", "n", "coef", "se", "t", "p", "r2"]
    print(res[cols].round(4).to_string(index=False))


if __name__ == "__main__":
    main()
