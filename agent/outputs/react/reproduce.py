"""从原始数据独立复现《生成式 AI 冲击与企业价值》主结果。

流程：
  1. 读取原始日行情 + 沪深300指数，构造市场收益率
  2. 市场模型估计窗口 [-250,-30]（至少 120 个有效观测）估计 alpha/beta
  3. 计算 AR 与 CAR[-1,1] / CAR[-5,5] / CAR[-10,10]（有效交易日 >= 2/3 窗口长度）
  4. 合并 AI 暴露度、行业分类，构造控制变量
  5. 主回归（GPT-4 事件）、分组 Welch t 检验、对比事件（ChatGPT）、安慰剂检验
输出：agent/outputs/react/results.json
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)

EST_START, EST_END = -250, -30
MIN_EST = 120
WINDOWS = {"m1p1": (-1, 1), "m5p5": (-5, 5), "m10p10": (-10, 10)}
MIN_DAYS = {"m1p1": 3, "m5p5": 9, "m10p10": 16}
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]

GPT4_DATE = "2023-03-15"
CHATGPT_DATE = "2022-11-30"
PLACEBO_DATES = ["2022-06-15", "2022-08-17", "2022-09-15", "2022-10-19"]

FIN_KW = "银行|证券|保险|信托|期货|租赁|金控|金融|人寿|人保|太保|财险"


# --------------------------------------------------------------------------
# 1. 数据读取
# --------------------------------------------------------------------------
def load_raw():
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["rm"] = idx["close"].pct_change()
    stocks = pd.read_csv(RAW / "stock_list.csv", dtype={"code": str})
    ind = pd.read_csv(RAW / "industry_map.csv")
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    return daily, idx, stocks, ind, ai


def build_universe(stocks: pd.DataFrame, ind: pd.DataFrame) -> pd.DataFrame:
    """事件研究样本：2021-09-01 前上市、剔除 ST 与金融行业。"""
    u = stocks.copy()
    u["list_date"] = pd.to_datetime(u["list_date"])
    u = u[u["list_date"] < pd.Timestamp("2021-09-01")].copy()
    u = u.merge(ind, on="symbol", how="left")
    # 剔除金融行业（行业分类 + 名称关键词）
    u = u[u["industry"] != "金融行业"]
    u = u[~u["name"].astype(str).str.contains(FIN_KW, regex=True, na=False)]
    # 剔除 ST
    u = u[~u["name"].astype(str).str.contains("ST", case=False, na=False)]
    return u.reset_index(drop=True)


# --------------------------------------------------------------------------
# 2. 事件研究
# --------------------------------------------------------------------------
def event_study(daily: pd.DataFrame, idx: pd.DataFrame, event_date: str,
                universe: set) -> pd.DataFrame:
    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
    cal_dates = cal["date"].tolist()
    rm_map = dict(zip(cal["date"], cal["rm"]))
    event_pos = next(i for i, d in enumerate(cal_dates) if d >= pd.Timestamp(event_date))

    est_dates = [cal_dates[p] for p in range(event_pos + EST_START, event_pos + EST_END + 1)
                 if 0 <= p < len(cal_dates)]
    est_set = set(est_dates)
    win_dates = {
        k: [cal_dates[event_pos + off] for off in range(lo, hi + 1)
            if 0 <= event_pos + off < len(cal_dates)]
        for k, (lo, hi) in WINDOWS.items()
    }
    all_win = set(sum(win_dates.values(), []))
    pre_date = cal_dates[event_pos - 1]

    rows = []
    for sym, g in daily.groupby("symbol", sort=False):
        if sym not in universe:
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
        if var_m <= 0:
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
            "momentum": (1 + r).prod() - 1,
            "n_est": len(est),
        }
        for k, ds in win_dates.items():
            vals = [ar_map.get(d, np.nan) for d in ds]
            vals = [v for v in vals if pd.notna(v)]
            rec[f"n_{k}"] = len(vals)
            rec[f"car_{k}"] = float(np.sum(vals)) if len(vals) >= MIN_DAYS[k] else np.nan

        # 规模：事件前一日流通市值 = 成交额 / 换手率
        pre = g[g["date"] == pre_date]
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


# --------------------------------------------------------------------------
# 3. 面板构造
# --------------------------------------------------------------------------
def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddof=1)


def build_panel(ev: pd.DataFrame, ai: pd.DataFrame, ind: pd.DataFrame) -> pd.DataFrame:
    ai_ok = ai[ai["status"] == "ok"].copy()
    df = ev.merge(ai_ok[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
    df = df.merge(ind, on="symbol", how="left")
    df["industry"] = df["industry"].fillna("未知")
    df["ai_log"] = np.log1p(df["ai_exposure"])
    df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
    df = df.dropna(subset=CONTROLS + ["ai_log", "ai_broad_log"]).copy()
    df["ai_z"] = zscore(df["ai_log"])
    df["ai_broad_z"] = zscore(df["ai_broad_log"])
    return df.reset_index(drop=True)


def add_ind_group(df: pd.DataFrame) -> pd.DataFrame:
    """行业固定效应分组：观测数 >= 5 的行业单独设虚拟变量，其余归入"其他"。"""
    vc = df["industry"].value_counts()
    keep = vc[vc >= 5].index.tolist()
    df = df.copy()
    df["ind_grp"] = np.where(df["industry"].isin(keep), df["industry"], "其他")
    return df


def fit_ols(df: pd.DataFrame, dep: str, key: str, fe: bool = True):
    d = df.dropna(subset=[dep, key] + CONTROLS).copy().reset_index(drop=True)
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


# --------------------------------------------------------------------------
# 4. 主流程
# --------------------------------------------------------------------------
def main():
    daily, idx, stocks, ind, ai = load_raw()
    universe = build_universe(stocks, ind)
    uni_set = set(universe["symbol"])
    print(f"[sample] 事件研究样本（2021-09-01 前上市、非 ST、非金融）: {len(universe)} 只")

    # ---- 事件研究 ----
    ev_gpt4 = event_study(daily, idx, GPT4_DATE, uni_set)
    ev_cg = event_study(daily, idx, CHATGPT_DATE, uni_set)
    ev_plac = []
    for d in PLACEBO_DATES:
        p = event_study(daily, idx, d, uni_set)
        p["event"] = d
        ev_plac.append(p)
    ev_plac = pd.concat(ev_plac, ignore_index=True)

    print(f"[event study] GPT-4: {len(ev_gpt4)} 只, 有效 CAR[-5,5]={ev_gpt4['car_m5p5'].notna().sum()}")
    print(f"[event study] ChatGPT: {len(ev_cg)} 只, 有效 CAR[-5,5]={ev_cg['car_m5p5'].notna().sum()}")
    print(f"[event study] Placebo: {len(ev_plac)} 行")

    # ---- 面板 ----
    g4 = add_ind_group(build_panel(ev_gpt4, ai, ind))
    cg = add_ind_group(build_panel(ev_cg, ai, ind))
    print(f"[panel] GPT-4 回归样本 N={len(g4)}; ChatGPT 回归样本 N={len(cg)}")

    results = {}

    # ---- 主回归：GPT-4，CAR[-5,5]，宽口径，含控制变量 + 行业 FE ----
    main_res = fit_ols(g4, "car_m5p5", "ai_broad_z", fe=True)
    results["gpt4_main"] = main_res
    print("[gpt4_main]", main_res)

    # ---- 分组 Welch t 检验（按未标准化 log 宽口径暴露度中位数分组）----
    sub = g4.dropna(subset=["car_m5p5"]).copy()
    med = sub["ai_broad_log"].median()
    high = sub[sub["ai_broad_log"] > med]["car_m5p5"]
    low = sub[sub["ai_broad_log"] <= med]["car_m5p5"]
    t, p = stats.ttest_ind(high, low, equal_var=False)
    results["group_ttest"] = {
        "n_high": int(len(high)),
        "n_low": int(len(low)),
        "high_mean": float(high.mean()),
        "low_mean": float(low.mean()),
        "diff": float(high.mean() - low.mean()),
        "t": float(t),
        "p": float(p),
    }
    print("[group_ttest]", results["group_ttest"])

    # ---- 对比事件：ChatGPT，同样设定 ----
    cg_res = fit_ols(cg, "car_m5p5", "ai_broad_z", fe=True)
    results["chatgpt_main"] = {k: cg_res[k] for k in ["n", "coef", "se", "t", "p"]}
    print("[chatgpt_main]", cg_res)

    # ---- 安慰剂检验 ----
    # 4 个事件日样本纵向合并后统一确定行业 FE 分组；AI 暴露度在每个事件子样本内分别 z-score
    plac = ev_plac.merge(ai[ai["status"] == "ok"][["symbol", "ai_exposure", "ai_exposure_broad"]],
                         on="symbol", how="inner")
    plac = plac.merge(ind, on="symbol", how="left")
    plac["industry"] = plac["industry"].fillna("未知")
    plac["ai_broad_log"] = np.log1p(plac["ai_exposure_broad"])
    plac = plac.dropna(subset=CONTROLS + ["ai_broad_log"]).copy()
    plac["ai_broad_z"] = plac.groupby("event")["ai_broad_log"].transform(zscore)
    plac = add_ind_group(plac)  # 合并样本统一分组

    placebo_out = {}
    for d in PLACEBO_DATES:
        g = plac[plac["event"] == d]
        r = fit_ols(g, "car_m5p5", "ai_broad_z", fe=True)
        placebo_out[d] = {"coef": r["coef"], "p": r["p"]}
        print(f"[placebo {d}] N={r['n']} coef={r['coef']:.4f} p={r['p']:.4f}")
    results["placebo"] = placebo_out

    # ---- 写出 ----
    with open(OUT / "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("\n=== results.json ===")
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
