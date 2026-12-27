"""从原始数据独立复现《生成式 AI 冲击与企业价值》主结果。

输入（只读）：
  data/raw/stock_daily.csv.gz   个股日行情（后复权收盘价、成交额、换手率）
  data/raw/index_000300.csv     沪深300 指数日行情
  data/raw/industry_map.csv     行业分类
  data/raw/stock_list.csv       股票列表（含上市日期）
  data/processed/ai_exposure.csv 年报 AI 词频（AI 暴露度原始计数）

输出：
  agent/outputs/react/results.json

流程：
  1) 事件研究（市场模型，估计窗口 [-250,-30]，至少 120 个有效观测）
     -> AR / CAR[-1,1], CAR[-5,5], CAR[-10,10]
  2) 横截面回归（HC1 稳健标准误 + 行业固定效应）
  3) 分组 Welch t 检验
  4) 对比事件（ChatGPT 2022-11-30）
  5) 安慰剂检验（4 个事件前日期，合并样本统一确定行业 FE 分组）
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

# ---------------------------------------------------------------- 路径
HERE = Path(__file__).resolve().parent          # agent/outputs/react
ROOT = HERE.parents[2]                          # 仓库根目录
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
OUT = HERE / "results.json"

# ---------------------------------------------------------------- 参数
EST_START, EST_END = -250, -30
MIN_EST = 120
WINDOWS = {"m1p1": (-1, 1), "m5p5": (-5, 5), "m10p10": (-10, 10)}
MIN_DAYS = {"m1p1": 3, "m5p5": 9, "m10p10": 16}
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]
MAIN_EVENT = "2023-03-15"          # GPT-4 发布
COMPARE_EVENT = "2022-11-30"       # ChatGPT 发布
PLACEBO_DATES = ["2022-06-15", "2022-08-17", "2022-09-15", "2022-10-19"]
LIST_CUTOFF = "2021-09-01"         # 上市日期早于该日
FIN_KW = "银行|证券|保险|信托|期货|租赁|金控|金融|人寿|人保|太保|财险"
MIN_IND_OBS = 5                    # 行业 FE：观测数 >= 5 单独设虚拟变量


# ================================================================ 工具
def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddof=1)


def load_raw():
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["rm"] = idx["close"].pct_change()
    ind = pd.read_csv(RAW / "industry_map.csv")
    stocks = pd.read_csv(RAW / "stock_list.csv", dtype={"code": str})
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    return daily, idx, ind, stocks, ai


def build_universe(stocks: pd.DataFrame, ind: pd.DataFrame, ai: pd.DataFrame) -> pd.DataFrame:
    """事件研究样本：2021-09-01 前上市、剔除 ST 与金融行业、有 AI 暴露度。"""
    u = stocks.copy()
    u["list_date"] = pd.to_datetime(u["list_date"])
    u = u[u["list_date"] < pd.Timestamp(LIST_CUTOFF)]
    # 剔除 ST / *ST / 退市整理等
    u = u[~u["name"].astype(str).str.contains("ST|退", regex=True, na=False)]
    u = u.merge(ind, on="symbol", how="left")
    u["industry"] = u["industry"].fillna("未知")
    # 剔除金融行业（行业分类 + 名称关键词）
    u = u[u["industry"] != "金融行业"]
    u = u[~u["name"].astype(str).str.contains(FIN_KW, regex=True, na=False)]
    # 有 AI 暴露度（解析成功且非缺失）
    ai_ok = ai[ai["status"] == "ok"][["symbol", "ai_exposure", "ai_exposure_broad"]]
    ai_ok = ai_ok.dropna(subset=["ai_exposure_broad"])
    u = u.merge(ai_ok, on="symbol", how="inner")
    return u.reset_index(drop=True)


# ================================================================ 事件研究
def event_study(daily: pd.DataFrame, idx: pd.DataFrame, universe: pd.DataFrame,
                event_date: str) -> pd.DataFrame:
    """市场模型估计 AR/CAR，返回每只股票一行。"""
    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
    cal_dates = cal["date"].tolist()
    rm_map = dict(zip(cal["date"], cal["rm"]))
    # 事件日：>= event_date 的第一个交易日
    event_pos = next(i for i, d in enumerate(cal_dates) if d >= pd.Timestamp(event_date))
    est_dates = [cal_dates[p] for p in range(event_pos + EST_START, event_pos + EST_END + 1)
                 if 0 <= p < len(cal_dates)]
    est_set = set(est_dates)
    win_dates = {k: [cal_dates[event_pos + off] for off in range(lo, hi + 1)
                     if 0 <= event_pos + off < len(cal_dates)]
                 for k, (lo, hi) in WINDOWS.items()}
    all_win = set(sum(win_dates.values(), []))
    pre_date = cal_dates[event_pos - 1]

    keep = set(universe["symbol"])
    rows = []
    for sym, g in daily[daily["symbol"].isin(keep)].groupby("symbol", sort=False):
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

        # 规模：事件前一日 成交额 / 换手率 ≈ 流通市值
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


def prep_sample(ev: pd.DataFrame, universe: pd.DataFrame) -> pd.DataFrame:
    """合并事件研究结果与 AI 暴露度 / 行业，构造 log 暴露度与 z-score。"""
    cols = ["symbol", "industry", "ai_exposure", "ai_exposure_broad"]
    df = ev.merge(universe[cols], on="symbol", how="inner")
    df["ai_log"] = np.log1p(df["ai_exposure"])
    df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
    df["ai_z"] = zscore(df["ai_log"])
    df["ai_broad_z"] = zscore(df["ai_broad_log"])
    df = df.dropna(subset=CONTROLS + ["ai_z", "ai_broad_z"]).copy()
    return df


def add_ind_fe(df: pd.DataFrame, min_obs: int = MIN_IND_OBS) -> pd.DataFrame:
    """行业固定效应分组：观测数 >= min_obs 的行业单独成组，其余归入“其他”。"""
    vc = df["industry"].value_counts()
    top = vc[vc >= min_obs].index.tolist()
    df = df.copy()
    df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
    return df


def fit_ols(df: pd.DataFrame, dep: str, key: str, fe: bool = True):
    d = df.dropna(subset=[dep] + CONTROLS + [key]).copy()
    X = d[[key] + CONTROLS].reset_index(drop=True)
    if fe:
        dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True,
                              dtype=float).reset_index(drop=True)
        X = pd.concat([X, dums], axis=1)
    X = sm.add_constant(X)
    m = sm.OLS(d[dep].reset_index(drop=True), X).fit(cov_type="HC1")
    return {
        "n": int(m.nobs),
        "coef": float(m.params[key]),
        "se": float(m.bse[key]),
        "t": float(m.tvalues[key]),
        "p": float(m.pvalues[key]),
        "r2": float(m.rsquared),
    }


# ================================================================ 主流程
def main():
    daily, idx, ind, stocks, ai = load_raw()
    universe = build_universe(stocks, ind, ai)
    print(f"[样本] 事件研究样本（上市<{LIST_CUTOFF}、非ST、非金融、有AI暴露度）: {len(universe)} 只")

    # ---------- 1. 事件研究 ----------
    ev_main = event_study(daily, idx, universe, MAIN_EVENT)
    ev_cmp = event_study(daily, idx, universe, COMPARE_EVENT)
    print(f"[事件研究] GPT-4 事件有效 CAR[-5,5]: {ev_main['car_m5p5'].notna().sum()} 只；"
          f"ChatGPT 事件: {ev_cmp['car_m5p5'].notna().sum()} 只")

    # ---------- 2. 主回归（GPT-4，CAR[-5,5]，宽口径，含控制变量 + 行业 FE）----------
    g4 = add_ind_fe(prep_sample(ev_main, universe))
    print(f"[主回归样本] N={len(g4)}，行业 FE 组数={g4['ind_grp'].nunique()}")
    gpt4_main = fit_ols(g4, "car_m5p5", "ai_broad_z", fe=True)
    print("[主回归]", gpt4_main)

    # ---------- 3. 分组 Welch t 检验 ----------
    sub = g4.dropna(subset=["car_m5p5"]).copy()
    med = sub["ai_broad_log"].median()
    high = sub[sub["ai_broad_log"] > med]["car_m5p5"]
    low = sub[sub["ai_broad_log"] <= med]["car_m5p5"]
    t_stat, p_val = stats.ttest_ind(high, low, equal_var=False)
    group_ttest = {
        "n_high": int(len(high)), "n_low": int(len(low)),
        "high_mean": float(high.mean()), "low_mean": float(low.mean()),
        "diff": float(high.mean() - low.mean()),
        "t": float(t_stat), "p": float(p_val),
    }
    print("[分组 t 检验]", group_ttest)

    # ---------- 4. 对比事件（ChatGPT，含行业 FE）----------
    cg = add_ind_fe(prep_sample(ev_cmp, universe))
    chatgpt_main = fit_ols(cg, "car_m5p5", "ai_broad_z", fe=True)
    print("[ChatGPT 主回归]", chatgpt_main)

    # ---------- 5. 安慰剂检验 ----------
    plac_parts = []
    for d in PLACEBO_DATES:
        p = event_study(daily, idx, universe, d)
        p["event"] = d
        plac_parts.append(p)
    plac = pd.concat(plac_parts, ignore_index=True)
    # 合并样本内统一确定行业 FE 分组
    plac = plac.merge(universe[["symbol", "industry", "ai_exposure", "ai_exposure_broad"]],
                      on="symbol", how="inner")
    plac["ai_broad_log"] = np.log1p(plac["ai_exposure_broad"])
    # AI 暴露度在每个事件子样本内分别 z-score
    plac["ai_broad_z"] = plac.groupby("event")["ai_broad_log"].transform(zscore)
    plac = plac.dropna(subset=CONTROLS + ["ai_broad_z"]).copy()
    plac = add_ind_fe(plac)   # 合并样本统一分组
    print(f"[安慰剂] 合并样本 N={len(plac)}，行业 FE 组数={plac['ind_grp'].nunique()}")

    placebo = {}
    for d in PLACEBO_DATES:
        g = plac[plac["event"] == d]
        r = fit_ols(g, "car_m5p5", "ai_broad_z", fe=True)
        placebo[d] = {"coef": r["coef"], "p": r["p"]}
        print(f"[安慰剂 {d}] N={r['n']} coef={r['coef']:.4f} se={r['se']:.4f} "
              f"t={r['t']:.3f} p={r['p']:.4f}")

    # ---------- 写出结果 ----------
    results = {
        "gpt4_main": gpt4_main,
        "group_ttest": group_ttest,
        "chatgpt_main": {k: chatgpt_main[k] for k in ["n", "coef", "se", "t", "p"]},
        "placebo": placebo,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print("\n结果已写入:", OUT)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
