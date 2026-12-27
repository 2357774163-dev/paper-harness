# -*- coding: utf-8 -*-
"""
《生成式 AI 冲击与企业价值》主结果复现脚本
================================================
从原始数据（data/raw/*、data/processed/ai_exposure.csv）出发，独立完成：
  1) 事件研究：市场模型（沪深300 为市场收益），估计窗口 [-250,-30]，>=120 有效观测，
     AR = R_i - (alpha + beta*R_m)，CAR[-1,1] / CAR[-5,5] / CAR[-10,10]
  2) AI 暴露度：ai_exposure_broad 取 ln(1+x) 后在回归样本内 z-score
  3) 控制变量：规模、换手率、波动率、动量、Beta
  4) 行业固定效应：观测数 >= 5 的行业单独设虚拟变量，其余归入"其他"
  5) HC1 稳健标准误
  6) 主回归（GPT-4）、分组 Welch t 检验、对比事件（ChatGPT）、4 个安慰剂日

运行： python agent/outputs/plan_execute/reproduce.py
输出： agent/outputs/plan_execute/results.json
      agent/outputs/plan_execute/event_study_all.csv
      agent/outputs/plan_execute/panel_gpt4.csv / panel_chatgpt.csv / panel_placebo.csv
"""
import json
import os

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

# ----------------------------------------------------------------------------
# 路径与全局设定
# ----------------------------------------------------------------------------
OUT = os.path.dirname(os.path.abspath(__file__)) + os.sep
RAW = "data/raw/"
PROC = "data/processed/"

EVENTS = {
    "gpt4": "2023-03-15",      # 主事件：GPT-4 发布
    "chatgpt": "2022-11-30",   # 对比事件：ChatGPT 发布
    "p1": "2022-06-15",        # 安慰剂
    "p2": "2022-08-17",
    "p3": "2022-09-15",
    "p4": "2022-10-19",
}
PLACEBO_KEYS = ["p1", "p2", "p3", "p4"]
PLACEBO_DATES = [EVENTS[k] for k in PLACEBO_KEYS]

EST_LO, EST_HI = -250, -30     # 估计窗口
MIN_OBS = 120                  # 估计窗口最少有效观测
WINDOWS = {"car_m1p1": (-1, 1), "car_m5p5": (-5, 5), "car_m10p10": (-10, 10)}
LIST_CUTOFF = "2021-09-01"     # 上市日期截止
MIN_IND_OBS = 5                # 行业 FE 分组阈值

CTRL = ["size", "turnover_mean", "vol", "momentum", "beta"]
Y = "car_m5p5"
XKEY = "ai_z"


# ----------------------------------------------------------------------------
# 1. 读取原始数据
# ----------------------------------------------------------------------------
def load_data():
    daily = pd.read_csv(RAW + "stock_daily.csv.gz",
                        usecols=["date", "close", "turnover", "amount", "symbol"])
    daily["date"] = pd.to_datetime(daily["date"])
    daily = daily.sort_values(["symbol", "date"]).reset_index(drop=True)

    idx = pd.read_csv(RAW + "index_000300.csv", usecols=["date", "close"])
    idx["date"] = pd.to_datetime(idx["date"])
    idx = idx.sort_values("date").reset_index(drop=True)
    idx["rm"] = idx["close"].pct_change()          # 市场（沪深300）日收益率

    ind = pd.read_csv(RAW + "industry_map.csv")
    slist = pd.read_csv(RAW + "stock_list.csv")
    ai = pd.read_csv(PROC + "ai_exposure.csv")
    return daily, idx, ind, slist, ai


def build_returns(daily, idx):
    """个股日收益率（后复权收盘价 pct_change）并对齐市场收益率。"""
    daily["ret"] = daily.groupby("symbol")["close"].pct_change()
    daily = daily.merge(idx[["date", "rm"]], on="date", how="left")
    return daily


# ----------------------------------------------------------------------------
# 2. 单个事件日的事件研究
# ----------------------------------------------------------------------------
def event_study(daily, event_date):
    """用 [-250,-30] 窗口估计市场模型，计算 AR/CAR 与估计窗口控制变量。"""
    dates = np.sort(daily["date"].unique())
    pos = int(np.searchsorted(dates, np.datetime64(event_date)))
    if pos >= len(dates) or dates[pos] != np.datetime64(event_date):
        raise ValueError(f"事件日 {event_date} 不在交易日历中")
    e = pos

    est_dates = dates[max(0, e + EST_LO): e + EST_HI + 1]
    win_dates = dates[max(0, e - 10): e + 11]

    est = daily[daily["date"].isin(est_dates)]
    win = daily[daily["date"].isin(win_dates)]

    rows = []
    for sym, g in est.groupby("symbol"):
        g = g.dropna(subset=["ret", "rm"])
        n = len(g)
        if n < MIN_OBS:
            continue
        x = g["rm"].to_numpy()
        y = g["ret"].to_numpy()
        X = np.column_stack([np.ones(n), x])
        bhat, *_ = np.linalg.lstsq(X, y, rcond=None)
        rows.append({
            "symbol": sym,
            "alpha": bhat[0],
            "beta": bhat[1],
            "n_est": n,
            "turnover_mean": g["turnover"].mean(),          # 换手率
            "vol": y.std(ddof=1),                           # 波动率
            "momentum": float(np.prod(1.0 + y) - 1.0),      # 动量
        })
    est_stats = pd.DataFrame(rows)

    # 事件窗口 AR / CAR
    w = win.merge(est_stats[["symbol", "alpha", "beta"]], on="symbol", how="inner")
    w["ar"] = w["ret"] - (w["alpha"] + w["beta"] * w["rm"])
    w["rel"] = w["date"].map({d: i - e for i, d in enumerate(dates)})

    car_rows = []
    for sym, g in w.groupby("symbol"):
        g = g.set_index("rel")
        rec = {"symbol": sym}
        for name, (lo, hi) in WINDOWS.items():
            sub = g.loc[(g.index >= lo) & (g.index <= hi), "ar"]
            rec[name] = sub.sum() if len(sub) == (hi - lo + 1) else np.nan
        car_rows.append(rec)
    car = pd.DataFrame(car_rows)

    # 规模 = ln(事件前一日成交额 / 换手率)
    prev_date = dates[e - 1]
    prev = daily.loc[daily["date"] == prev_date, ["symbol", "amount", "turnover"]].copy()
    prev["size"] = np.log(prev["amount"] / prev["turnover"])
    prev = prev[["symbol", "size"]]

    out = est_stats.merge(car, on="symbol", how="left").merge(prev, on="symbol", how="left")
    out["event_date"] = event_date
    return out


# ----------------------------------------------------------------------------
# 3. 样本筛选 + 面板构造
# ----------------------------------------------------------------------------
def build_universe(ind, slist, ai):
    """2021-09-01 前上市、剔除 ST 与金融行业、有 AI 暴露度。"""
    slist["list_date"] = pd.to_datetime(slist["list_date"])
    listed = set(slist.loc[slist["list_date"] < LIST_CUTOFF, "symbol"])
    st = set(slist.loc[slist["name"].astype(str).str.contains("ST", case=False, na=False), "symbol"])
    fin = set(ind.loc[ind["industry"] == "金融行业", "symbol"])
    universe = listed - st - fin

    ai_ok = ai.loc[ai["ai_exposure_broad"].notna(),
                   ["symbol", "ai_exposure", "ai_exposure_broad"]].copy()
    ai_ok["ln_ai_broad"] = np.log1p(ai_ok["ai_exposure_broad"])
    ai_ok["ln_ai_core"] = np.log1p(ai_ok["ai_exposure"])
    return universe, ai_ok, len(listed), len(st), len(fin)


def make_panel(allev, key, universe, ai_ok, ind):
    """事件研究样本 ∩ AI 暴露度 ∩ 控制变量不缺失。"""
    ev = allev[allev["event_key"] == key].copy()
    ev = ev[ev["symbol"].isin(universe)]
    p = ev.merge(ai_ok, on="symbol", how="inner")
    p = p.merge(ind, on="symbol", how="left")
    p["industry"] = p["industry"].fillna("其他")
    p = p.dropna(subset=[Y, "size", "turnover_mean", "vol", "momentum", "beta"])
    return p.reset_index(drop=True)


def add_fe(p, min_obs=MIN_IND_OBS):
    """行业 FE：观测数 >= min_obs 的行业单独设虚拟变量，其余归入'其他'。"""
    vc = p["industry"].value_counts()
    keep = set(vc[vc >= min_obs].index)
    p["ind_fe"] = np.where(p["industry"].isin(keep), p["industry"], "其他")
    return p


def zscore(p, col="ln_ai_broad"):
    p["ai_z"] = (p[col] - p[col].mean()) / p[col].std(ddof=1)
    return p


# ----------------------------------------------------------------------------
# 4. 回归工具
# ----------------------------------------------------------------------------
def build_design(df, xkey=XKEY, ctrl=CTRL, fe_col="ind_fe"):
    d = df.dropna(subset=[Y, xkey] + ctrl + [fe_col]).copy()
    X = d[[xkey] + ctrl].astype(float)
    dummies = pd.get_dummies(d[fe_col], prefix="ind", drop_first=True).astype(float)
    X = pd.concat([X, dummies], axis=1)
    X = sm.add_constant(X, has_constant="add")
    return d, X.astype(float)


def fit_hc1(df, xkey=XKEY, ctrl=CTRL, fe_col="ind_fe"):
    d, X = build_design(df, xkey, ctrl, fe_col)
    model = sm.OLS(d[Y].astype(float), X).fit(cov_type="HC1")
    return model, d, X


def summarize(model, xkey=XKEY):
    return {
        "n": int(model.nobs),
        "coef": float(model.params[xkey]),
        "se": float(model.bse[xkey]),
        "t": float(model.tvalues[xkey]),
        "p": float(model.pvalues[xkey]),
        "r2": float(model.rsquared),
    }


def r6(x):
    return round(float(x), 6)


# ----------------------------------------------------------------------------
# 5. 主流程
# ----------------------------------------------------------------------------
def main():
    print("=" * 78)
    print("《生成式 AI 冲击与企业价值》主结果复现")
    print("=" * 78)

    daily, idx, ind, slist, ai = load_data()
    daily = build_returns(daily, idx)
    print(f"[数据] 个股日行情 {len(daily):,} 行 / {daily['symbol'].nunique()} 只股票 / "
          f"{daily['date'].nunique()} 个交易日；指数 {len(idx)} 行")

    universe, ai_ok, n_listed, n_st, n_fin = build_universe(ind, slist, ai)
    print(f"[样本] 上市<{LIST_CUTOFF}: {n_listed}；ST: {n_st}；金融行业: {n_fin}；"
          f"事件研究样本: {len(universe)}；AI 暴露度非缺失: {len(ai_ok)}")

    # ---- 各事件日事件研究 ----
    all_ev = []
    for key, d in EVENTS.items():
        ev = event_study(daily, d)
        ev["event_key"] = key
        all_ev.append(ev)
        print(f"[事件研究] {key:8s} {d}: 有效市场模型估计 {len(ev)} 只, "
              f"CAR[-5,5] 非缺失 {int(ev['car_m5p5'].notna().sum())}")
    allev = pd.concat(all_ev, ignore_index=True)
    allev.to_csv(OUT + "event_study_all.csv", index=False)

    # ---- GPT-4 主回归面板 ----
    g = zscore(add_fe(make_panel(allev, "gpt4", universe, ai_ok, ind)))
    g.to_csv(OUT + "panel_gpt4.csv", index=False)
    print(f"\n[面板] GPT-4 回归样本 N={len(g)}，行业 FE 组数={g['ind_fe'].nunique()}，"
          f"归入'其他'={int((g['ind_fe'] == '其他').sum())}")

    # ---- ChatGPT 对比事件面板 ----
    c = zscore(add_fe(make_panel(allev, "chatgpt", universe, ai_ok, ind)))
    c.to_csv(OUT + "panel_chatgpt.csv", index=False)
    print(f"[面板] ChatGPT 回归样本 N={len(c)}，行业 FE 组数={c['ind_fe'].nunique()}")

    # ---- 安慰剂面板：4 日纵向合并后统一确定行业 FE 分组；AI 暴露度在各子样本内分别 z-score ----
    pl = pd.concat([make_panel(allev, k, universe, ai_ok, ind) for k in PLACEBO_KEYS],
                   ignore_index=True)
    pl = add_fe(pl)   # 在合并样本中统一确定 FE 分组
    pl["ai_z"] = pl.groupby("event_key")["ln_ai_broad"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=1))
    pl.to_csv(OUT + "panel_placebo.csv", index=False)
    print(f"[面板] 安慰剂合并样本 N={len(pl)}，各事件 N={pl['event_key'].value_counts().to_dict()}，"
          f"统一 FE 组数={pl['ind_fe'].nunique()}，归入'其他'={int((pl['ind_fe'] == '其他').sum())}")

    # ---- 主回归：GPT-4 ----
    m_g, d_g, X_g = fit_hc1(g)
    s_g = summarize(m_g)
    print("\n" + "-" * 78)
    print("【1】GPT-4 主回归  CAR[-5,5] ~ ai_z + 控制变量 + 行业FE (HC1)")
    print(f"     N={s_g['n']}  coef={s_g['coef']:.6f}  se={s_g['se']:.6f}  "
          f"t={s_g['t']:.4f}  p={s_g['p']:.6f}  R2={s_g['r2']:.6f}")
    print(f"     设计矩阵列数={X_g.shape[1]}（常数+ai_z+5控制变量+{X_g.shape[1]-7}个行业虚拟变量）")

    # ---- 分组 Welch t 检验 ----
    med = d_g["ln_ai_broad"].median()
    high = d_g.loc[d_g["ln_ai_broad"] > med, Y]
    low = d_g.loc[d_g["ln_ai_broad"] <= med, Y]
    tt = stats.ttest_ind(high, low, equal_var=False)
    diff = float(high.mean() - low.mean())
    print("\n" + "-" * 78)
    print(f"【2】分组 Welch t 检验（按未标准化 ln_ai_broad 中位数 {med:.4f} 分组）")
    print(f"     n_high={len(high)}  n_low={len(low)}  high_mean={high.mean():.6f}  "
          f"low_mean={low.mean():.6f}  diff={diff:.6f}  t={tt.statistic:.4f}  p={tt.pvalue:.6f}")

    # ---- 对比事件：ChatGPT ----
    m_c, d_c, X_c = fit_hc1(c)
    s_c = summarize(m_c)
    print("\n" + "-" * 78)
    print("【3】ChatGPT 对比事件主回归  CAR[-5,5] ~ ai_z + 控制变量 + 行业FE (HC1)")
    print(f"     N={s_c['n']}  coef={s_c['coef']:.6f}  se={s_c['se']:.6f}  "
          f"t={s_c['t']:.4f}  p={s_c['p']:.6f}  R2={s_c['r2']:.6f}")

    # ---- 安慰剂检验 ----
    print("\n" + "-" * 78)
    print("【4】安慰剂检验（合并样本统一 FE 分组；各子样本内分别 z-score）")
    placebo = {}
    for dt in PLACEBO_DATES:
        sub = pl[pl["event_date"] == dt].copy()
        m, d, X = fit_hc1(sub)
        s = summarize(m)
        placebo[dt] = {"coef": r6(s["coef"]), "p": r6(s["p"])}
        print(f"     {dt}: N={s['n']}  coef={s['coef']:.6f}  se={s['se']:.6f}  "
              f"t={s['t']:.4f}  p={s['p']:.6f}  R2={s['r2']:.6f}")

    # ---- 写出 results.json ----
    results = {
        "gpt4_main": {"n": s_g["n"], "coef": r6(s_g["coef"]), "se": r6(s_g["se"]),
                      "t": r6(s_g["t"]), "p": r6(s_g["p"]), "r2": r6(s_g["r2"])},
        "group_ttest": {"n_high": int(len(high)), "n_low": int(len(low)),
                        "high_mean": r6(high.mean()), "low_mean": r6(low.mean()),
                        "diff": r6(diff), "t": r6(tt.statistic), "p": r6(tt.pvalue)},
        "chatgpt_main": {"n": s_c["n"], "coef": r6(s_c["coef"]), "se": r6(s_c["se"]),
                         "t": r6(s_c["t"]), "p": r6(s_c["p"])},
        "placebo": placebo,
    }
    with open(OUT + "results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 78)
    print("results.json 已写出：", OUT + "results.json")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return results


if __name__ == "__main__":
    main()
