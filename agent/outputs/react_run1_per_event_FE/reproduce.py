"""从原始数据独立复现《生成式 AI 冲击与企业价值》主结果。

流程：
  1. 读原始日行情 + 沪深300指数 -> 计算个股日收益与市场收益
  2. 市场模型估计窗口 [-250,-30]（至少 120 个有效观测）估计 alpha/beta
  3. 计算 AR 与 CAR[-1,1] / CAR[-5,5] / CAR[-10,10]
  4. 合并 AI 暴露度（ai_exposure.csv）与行业分类，构造控制变量
  5. 横截面回归（HC1 稳健标准误 + 行业固定效应）
  6. 分组 Welch t 检验、对比事件（ChatGPT）、安慰剂检验

输出：agent/outputs/react/results.json
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] if (HERE.parents[1] / "data").exists() else Path.cwd()
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
OUT = HERE

# ---------------- 参数 ----------------
EST_START, EST_END = -250, -30
MIN_EST = 120
WINDOWS = {"m1p1": (-1, 1), "m5p5": (-5, 5), "m10p10": (-10, 10)}
MIN_DAYS = {"m1p1": 3, "m5p5": 9, "m10p10": 16}
EVENT_GPT4 = "2023-03-15"
EVENT_CHATGPT = "2022-11-30"
PLACEBO_DATES = ["2022-06-15", "2022-08-17", "2022-09-15", "2022-10-19"]
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]
LIST_CUTOFF = pd.Timestamp("2021-09-01")
FIN_KEYWORD = "金融"


# ---------------- 数据加载 ----------------
def load_raw():
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["rm"] = idx["close"].pct_change()
    return daily, idx


def build_universe():
    """样本筛选：2021-09-01 前上市、剔除 ST、剔除金融行业。"""
    sl = pd.read_csv(RAW / "stock_list.csv")
    sl["list_date"] = pd.to_datetime(sl["list_date"])
    keep = sl["list_date"] < LIST_CUTOFF
    keep &= ~sl["name"].astype(str).str.contains("ST", na=False)
    uni = sl.loc[keep, ["symbol", "code", "name"]].copy()

    ind = pd.read_csv(RAW / "industry_map.csv")
    uni = uni.merge(ind, on="symbol", how="left")
    uni["industry"] = uni["industry"].fillna("未知")
    uni = uni[~uni["industry"].str.contains(FIN_KEYWORD, na=False)].copy()
    return uni


# ---------------- 事件研究 ----------------
def event_study(daily, idx, event_date, universe):
    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
    cal_dates = cal["date"].tolist()
    rm_map = dict(zip(cal["date"], cal["rm"]))
    n_cal = len(cal_dates)

    event_pos = next(i for i, d in enumerate(cal_dates) if d >= pd.Timestamp(event_date))
    est_dates = [cal_dates[p] for p in range(event_pos + EST_START, event_pos + EST_END + 1)
                 if 0 <= p < n_cal]
    est_set = set(est_dates)
    win_dates = {k: [cal_dates[event_pos + off] for off in range(lo, hi + 1)
                     if 0 <= event_pos + off < n_cal]
                 for k, (lo, hi) in WINDOWS.items()}
    all_win = set(sum(win_dates.values(), []))
    pre_date = cal_dates[event_pos - 1]

    syms = set(universe["symbol"])
    rows = []
    for sym, g in daily.groupby("symbol", sort=False):
        if sym not in syms:
            continue
        g = g.sort_values("date")
        g["ret"] = g["close"].pct_change()
        g["rm"] = g["date"].map(rm_map)

        est = g[g["date"].isin(est_set)].dropna(subset=["ret", "rm"])
        if len(est) < MIN_EST:
            continue
        r = est["ret"].to_numpy()
        m = est["rm"].to_numpy()
        var_m = m.var(ddof=1)
        if not np.isfinite(var_m) or var_m <= 0:
            continue
        beta = np.cov(r, m, ddof=1)[0, 1] / var_m
        alpha = r.mean() - beta * m.mean()

        gwin = g[g["date"].isin(all_win)].copy()
        gwin["ar"] = gwin["ret"] - (alpha + beta * gwin["rm"])
        ar_map = dict(zip(gwin["date"], gwin["ar"]))

        rec = {
            "symbol": sym,
            "alpha": alpha,
            "beta": beta,
            "vol": r.std(ddof=1),
            "turnover": est["turnover"].mean(),
            "momentum": float((1 + r).prod() - 1),
            "n_est": len(est),
        }
        for k, ds in win_dates.items():
            vals = [ar_map.get(d, np.nan) for d in ds]
            vals = [v for v in vals if pd.notna(v)]
            rec[f"n_{k}"] = len(vals)
            rec[f"car_{k}"] = float(np.sum(vals)) if len(vals) >= MIN_DAYS[k] else np.nan

        # 规模：事件前一日 成交额/换手率 近似流通市值
        pre = g[g["date"] == pre_date]
        mcap = np.nan
        if len(pre) and pre["turnover"].iloc[0] > 0:
            mcap = pre["amount"].iloc[0] / pre["turnover"].iloc[0]
        else:
            mm = est["amount"] / est["turnover"].replace(0, np.nan)
            mcap = mm.median()
        rec["mcap_pre"] = mcap
        rec["size"] = np.log(mcap) if pd.notna(mcap) and mcap > 0 else np.nan
        rows.append(rec)

    out = pd.DataFrame(rows)
    out["event_date"] = event_date
    return out


# ---------------- 回归样本构造 ----------------
def zscore(s):
    return (s - s.mean()) / s.std(ddof=1)


def prep(ev, ai, universe):
    df = ev.merge(universe[["symbol", "industry"]], on="symbol", how="inner")
    df = df.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
    df["ai_log"] = np.log1p(df["ai_exposure"])
    df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
    df = df.dropna(subset=CONTROLS + ["ai_log", "ai_broad_log"]).copy()
    # 标准化在回归样本内进行
    df["ai_z"] = zscore(df["ai_log"])
    df["ai_broad_z"] = zscore(df["ai_broad_log"])
    # 行业固定效应：观测数 >= 5 的行业单独设虚拟变量，其余归入“其他”
    vc = df["industry"].value_counts()
    top = vc[vc >= 5].index.tolist()
    df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
    return df


def fit(df, dep, key="ai_broad_z", fe=True):
    d = df.dropna(subset=[dep] + CONTROLS + [key]).copy().reset_index(drop=True)
    X = d[[key] + CONTROLS].copy()
    if fe:
        dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float)
        X = pd.concat([X, dums], axis=1)
    X = sm.add_constant(X)
    m = sm.OLS(d[dep], X).fit(cov_type="HC1")
    return {
        "n": int(m.nobs),
        "coef": float(m.params[key]),
        "se": float(m.bse[key]),
        "t": float(m.tvalues[key]),
        "p": float(m.pvalues[key]),
        "r2": float(m.rsquared),
    }


def main():
    daily, idx = load_raw()
    universe = build_universe()
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ai = ai[ai["status"] == "ok"].copy()
    print(f"universe (pre-2021-09-01, non-ST, non-financial): {len(universe)}")

    # ---- 事件研究 ----
    ev_gpt4 = event_study(daily, idx, EVENT_GPT4, universe)
    ev_cg = event_study(daily, idx, EVENT_CHATGPT, universe)
    print(f"GPT-4 event study: {len(ev_gpt4)} firms, valid CAR[-5,5]={ev_gpt4['car_m5p5'].notna().sum()}")
    print(f"ChatGPT event study: {len(ev_cg)} firms, valid CAR[-5,5]={ev_cg['car_m5p5'].notna().sum()}")

    g4 = prep(ev_gpt4, ai, universe)
    cg = prep(ev_cg, ai, universe)
    print(f"regression sample: GPT-4 N={len(g4)}, ChatGPT N={len(cg)}")

    results = {}

    # ---- 1. 主回归：GPT-4, CAR[-5,5], 宽口径, 控制变量 + 行业 FE ----
    results["gpt4_main"] = fit(g4, "car_m5p5", key="ai_broad_z", fe=True)

    # ---- 2. 分组 Welch t 检验（按未标准化 log 宽口径暴露度中位数）----
    sub = g4.dropna(subset=["car_m5p5"]).copy()
    med = sub["ai_broad_log"].median()
    high = sub.loc[sub["ai_broad_log"] > med, "car_m5p5"]
    low = sub.loc[sub["ai_broad_log"] <= med, "car_m5p5"]
    t, p = stats.ttest_ind(high, low, equal_var=False)
    results["group_ttest"] = {
        "n_high": int(len(high)), "n_low": int(len(low)),
        "high_mean": float(high.mean()), "low_mean": float(low.mean()),
        "diff": float(high.mean() - low.mean()),
        "t": float(t), "p": float(p),
    }

    # ---- 3. 对比事件：ChatGPT, 同设定 ----
    cg_main = fit(cg, "car_m5p5", key="ai_broad_z", fe=True)
    results["chatgpt_main"] = {k: cg_main[k] for k in ["n", "coef", "se", "t", "p"]}

    # ---- 4. 安慰剂检验 ----
    placebo = {}
    for d in PLACEBO_DATES:
        ev_p = event_study(daily, idx, d, universe)
        df_p = prep(ev_p, ai, universe)
        r = fit(df_p, "car_m5p5", key="ai_broad_z", fe=True)
        placebo[d] = {"coef": r["coef"], "p": r["p"]}
        print(f"placebo {d}: N={r['n']} coef={r['coef']:.4f} p={r['p']:.4f}")
    results["placebo"] = placebo

    # ---- 附加诊断（不写入 results.json 的必需字段，仅打印）----
    print("\n--- 附加诊断 ---")
    for dep in ["car_m1p1", "car_m5p5", "car_m10p10"]:
        r = fit(g4, dep, key="ai_broad_z", fe=True)
        print(f"GPT-4 {dep}: N={r['n']} coef={r['coef']:.4f} t={r['t']:.2f} p={r['p']:.4f} r2={r['r2']:.4f}")
    r = fit(g4, "car_m5p5", key="ai_z", fe=True)
    print(f"GPT-4 core measure: N={r['n']} coef={r['coef']:.4f} t={r['t']:.2f} p={r['p']:.4f}")
    r = fit(g4, "car_m5p5", key="ai_broad_z", fe=False)
    print(f"GPT-4 no FE: N={r['n']} coef={r['coef']:.4f} t={r['t']:.2f} p={r['p']:.4f}")
    r = fit(cg, "car_m5p5", key="ai_broad_z", fe=False)
    print(f"ChatGPT no FE: N={r['n']} coef={r['coef']:.4f} t={r['t']:.2f} p={r['p']:.4f}")

    with open(OUT / "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("\nresults.json written to", OUT / "results.json")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
