# -*- coding: utf-8 -*-
"""
《生成式 AI 冲击与企业价值》主结果复现脚本
================================================
从原始数据（data/raw/*、data/processed/ai_exposure.csv）出发，独立完成：
  1) 样本构建（上市日期、剔除 ST 与金融行业）
  2) 市场模型事件研究（估计窗口 [-250,-30]，>=120 有效观测），CAR[-1,1]/[-5,5]/[-10,10]
  3) AI 暴露度（ln(1+x) 后回归样本内 z-score）与控制变量（规模/换手率/波动率/动量/Beta）
  4) GPT-4 主回归（CAR[-5,5] ~ ai_z + controls + 行业FE，HC1）
  5) 按未标准化 log AI 暴露度中位数的分组 Welch t 检验
  6) ChatGPT 对比事件回归
  7) 四个安慰剂日期回归（合并样本统一确定行业 FE 分组，子样本内分别 z-score）

运行： python agent/outputs/plan_execute/reproduce.py
输出： agent/outputs/plan_execute/results.json
"""
import json
import os

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

# ----------------------------------------------------------------------------
# 路径与常量
# ----------------------------------------------------------------------------
RAW = "data/raw"
PROCESSED = "data/processed"
OUT = "agent/outputs/plan_execute"

EVENTS = {
    "gpt4": "2023-03-15",       # 主事件：GPT-4 发布
    "chatgpt": "2022-11-30",    # 对比事件：ChatGPT 发布
    "placebo_1": "2022-06-15",
    "placebo_2": "2022-08-17",
    "placebo_3": "2022-09-15",
    "placebo_4": "2022-10-19",
}
PLACEBOS = ["placebo_1", "placebo_2", "placebo_3", "placebo_4"]
CONTROLS = ["size", "turn", "vol", "mom", "beta"]

EST_LO, EST_HI = -250, -30      # 估计窗口
MIN_EST_OBS = 120               # 估计窗口最少有效观测
WIN_THRESH = {"car_m1p1": (-1, 1, 3), "car_m5p5": (-5, 5, 9), "car_m10p10": (-10, 10, 16)}
MIN_IND_OBS = 5                 # 行业 FE 单独设虚拟变量的最小观测数

os.makedirs(OUT, exist_ok=True)


# ----------------------------------------------------------------------------
# 1. 读取原始数据
# ----------------------------------------------------------------------------
def load_data():
    daily = pd.read_csv(f"{RAW}/stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(f"{RAW}/index_000300.csv", parse_dates=["date"])
    ind = pd.read_csv(f"{RAW}/industry_map.csv")
    slist = pd.read_csv(f"{RAW}/stock_list.csv")
    ai = pd.read_csv(f"{PROCESSED}/ai_exposure.csv")
    return daily, idx, ind, slist, ai


def build_panels(daily, idx):
    """交易日对齐 + 个股/市场日收益率 + 换手率/成交额宽表"""
    dates = pd.DatetimeIndex(np.sort(daily["date"].unique()))

    idx = idx[idx["date"].isin(dates)].sort_values("date").reset_index(drop=True)
    idx["rm"] = idx["close"].astype(float).pct_change()
    rm = idx.set_index("date")["rm"].reindex(dates)

    daily = daily.sort_values(["symbol", "date"])
    daily["close"] = daily["close"].astype(float)
    daily["ret"] = daily.groupby("symbol")["close"].pct_change()

    ret_wide = daily.pivot(index="date", columns="symbol", values="ret").reindex(dates)
    turn_wide = daily.pivot(index="date", columns="symbol", values="turnover").reindex(dates)
    amt_wide = daily.pivot(index="date", columns="symbol", values="amount").reindex(dates)
    return dates, rm, ret_wide, turn_wide, amt_wide


def build_pool(slist, ind, ret_wide):
    """公司池：2021-09-01 前上市、剔除 ST、剔除金融行业"""
    slist = slist.copy()
    slist["list_date"] = pd.to_datetime(slist["list_date"])
    pool = slist[slist["list_date"] <= pd.Timestamp("2021-09-01")].copy()
    pool = pool[~pool["name"].astype(str).str.contains("ST", case=False, na=False)]
    fin = set(ind.loc[ind["industry"].astype(str).str.contains("金融"), "symbol"])
    pool = pool[~pool["symbol"].isin(fin)]
    syms = [s for s in pool["symbol"].tolist() if s in ret_wide.columns]
    return syms


# ----------------------------------------------------------------------------
# 2. 市场模型与 CAR
# ----------------------------------------------------------------------------
def market_model(R, Rm, est_dates):
    """向量化 OLS：R_i = alpha_i + beta_i * R_m + e；有效观测 <120 则置缺失"""
    Re = R.loc[est_dates]
    x = Rm.loc[est_dates].values
    Y = Re.values
    mask = ~np.isnan(Y) & ~np.isnan(x)[:, None]
    n = mask.sum(axis=0).astype(float)
    xm = np.where(mask, x[:, None], np.nan)
    sx = np.nansum(xm, axis=0)
    sy = np.nansum(Y, axis=0)
    sxx = np.nansum(xm * xm, axis=0)
    sxy = np.nansum(xm * Y, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        beta = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        alpha = (sy - beta * sx) / n
    ok = n >= MIN_EST_OBS
    beta = np.where(ok, beta, np.nan)
    alpha = np.where(ok, alpha, np.nan)
    return alpha, beta, n


def event_study(event_date, R, Rm, dates):
    """返回该事件日的 CAR 面板（含 alpha/beta/n_est）"""
    pos = dates.get_indexer([pd.Timestamp(event_date)])[0]
    if pos < 0:
        raise ValueError(f"{event_date} 不是交易日")
    est_dates = dates[np.arange(max(pos + EST_LO, 0), pos + EST_HI + 1)]
    win_dates = dates[np.arange(pos - 10, pos + 11)]

    alpha, beta, n_est = market_model(R, Rm, est_dates)

    Rmw = Rm.loc[win_dates].values
    AR = R.loc[win_dates].values - (alpha[None, :] + beta[None, :] * Rmw[:, None])
    AR = pd.DataFrame(AR, index=win_dates, columns=R.columns)

    out = {}
    for label, (lo, hi, thr) in WIN_THRESH.items():
        sub = AR.iloc[10 + lo: 10 + hi + 1]
        cnt = sub.notna().sum()
        car = sub.sum(skipna=True).where(cnt >= thr, np.nan)
        out[label] = car
    res = pd.DataFrame(out)
    res["n_est"] = n_est
    res["alpha"] = alpha
    res["beta"] = beta
    return res


# ----------------------------------------------------------------------------
# 3. 控制变量
# ----------------------------------------------------------------------------
def event_controls(event_date, ret_wide, turn_wide, amt_wide, rm, dates):
    """规模、换手率、波动率、动量、Beta（均基于估计窗口 / 事件前一日）"""
    pos = dates.get_indexer([pd.Timestamp(event_date)])[0]
    est_dates = dates[np.arange(max(pos + EST_LO, 0), pos + EST_HI + 1)]
    prev_date = dates[pos - 1]

    Re = ret_wide.loc[est_dates]
    _, beta, n_est = market_model(ret_wide, rm, est_dates)

    df = pd.DataFrame(index=Re.columns)
    df["beta"] = beta
    df["vol"] = Re.std(ddof=1).values                       # 估计窗口日收益标准差
    df["turn"] = turn_wide.loc[est_dates].mean().values      # 估计窗口日均换手率
    df["mom"] = ((1 + Re).prod() - 1).values                 # 估计窗口累计收益
    a = amt_wide.loc[prev_date].astype(float)
    t = turn_wide.loc[prev_date].astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        df["size"] = np.log(a / t).reindex(df.index).values  # ln(成交额/换手率)
    df["n_est"] = n_est
    return df


# ----------------------------------------------------------------------------
# 4. 回归工具
# ----------------------------------------------------------------------------
def assign_ind_fe(df, keep):
    """观测数 >=5 的行业单独设虚拟变量，其余归入“其他”"""
    return np.where(df["industry"].isin(keep), df["industry"], "其他")


def run_ols(df, fe_col="ind_fe"):
    """CAR[-5,5] ~ ai_z + controls + 行业FE，HC1 稳健标准误"""
    X = df[["ai_z"] + CONTROLS].astype(float).copy()
    dummies = pd.get_dummies(df[fe_col], prefix="ind", drop_first=True).astype(float)
    X = pd.concat([X, dummies], axis=1)
    X = sm.add_constant(X)
    y = df["car_m5p5"].astype(float)
    m = sm.OLS(y, X).fit(cov_type="HC1")
    return {
        "n": int(m.nobs),
        "coef": float(m.params["ai_z"]),
        "se": float(m.bse["ai_z"]),
        "t": float(m.tvalues["ai_z"]),
        "p": float(m.pvalues["ai_z"]),
        "r2": float(m.rsquared),
    }, dummies.shape[1]


def zscore(s):
    return (s - s.mean()) / s.std(ddof=1)


# ----------------------------------------------------------------------------
# 主流程
# ----------------------------------------------------------------------------
def main():
    daily, idx, ind, slist, ai = load_data()
    dates, rm, ret_wide, turn_wide, amt_wide = build_panels(daily, idx)
    pool_syms = build_pool(slist, ind, ret_wide)
    print(f"[样本] 交易日 {len(dates)} 天 ({dates.min().date()} ~ {dates.max().date()})；"
          f"公司池 {len(pool_syms)} 只")

    R = ret_wide[pool_syms]
    Rm = rm.reindex(dates)

    # ---- 事件研究：所有事件日 ----
    car = {k: event_study(d, R, Rm, dates) for k, d in EVENTS.items()}
    for k, d in EVENTS.items():
        print(f"[CAR] {k:9s} {d} 有效 CAR[-5,5]={car[k]['car_m5p5'].notna().sum():5d} "
              f"均值={car[k]['car_m5p5'].mean(): .6f}")

    # ---- AI 暴露度 ----
    ai = ai[["symbol", "ai_exposure_broad"]].copy()
    ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
    ai = ai.set_index("symbol")

    indmap = ind.drop_duplicates("symbol").set_index("symbol")["industry"]

    # ---- 各事件日回归样本 ----
    def build_sample(key):
        ctrl = event_controls(EVENTS[key], ret_wide, turn_wide, amt_wide, rm, dates)
        df = ctrl.join(car[key][["car_m5p5"]], how="inner")
        df = df.join(ai[["log_ai"]], how="inner")
        df = df.dropna(subset=["car_m5p5", "log_ai"] + CONTROLS).copy()
        df["industry"] = df.index.map(indmap).fillna("未知")
        df["event"] = key
        return df

    # ---- (1) GPT-4 主回归 ----
    g = build_sample("gpt4")
    g["ai_z"] = zscore(g["log_ai"])
    vc = g["industry"].value_counts()
    keep = vc[vc >= MIN_IND_OBS].index.tolist()
    g["ind_fe"] = assign_ind_fe(g, keep)
    gpt4_main, ndum = run_ols(g)
    print(f"\n[主回归] N={gpt4_main['n']} coef={gpt4_main['coef']:.6f} se={gpt4_main['se']:.6f} "
          f"t={gpt4_main['t']:.4f} p={gpt4_main['p']:.6f} R2={gpt4_main['r2']:.6f} "
          f"(行业虚拟变量 {ndum} 个, 行业>=5 的组 {len(keep)} 个)")

    # ---- (2) 分组 Welch t 检验（未标准化 log_ai 中位数） ----
    med = g["log_ai"].median()
    high = g.loc[g["log_ai"] > med, "car_m5p5"].astype(float)
    low = g.loc[g["log_ai"] <= med, "car_m5p5"].astype(float)
    tstat, pval = stats.ttest_ind(high, low, equal_var=False)
    group_ttest = {
        "n_high": int(high.size),
        "n_low": int(low.size),
        "high_mean": float(high.mean()),
        "low_mean": float(low.mean()),
        "diff": float(high.mean() - low.mean()),
        "t": float(tstat),
        "p": float(pval),
    }
    print(f"[分组] median(log_ai)={med:.6f} n_high={group_ttest['n_high']} n_low={group_ttest['n_low']} "
          f"high={group_ttest['high_mean']:.6f} low={group_ttest['low_mean']:.6f} "
          f"diff={group_ttest['diff']:.6f} t={group_ttest['t']:.4f} p={group_ttest['p']:.6f}")

    # ---- (3) ChatGPT 对比事件 ----
    c = build_sample("chatgpt")
    c["ai_z"] = zscore(c["log_ai"])
    vc_c = c["industry"].value_counts()
    keep_c = vc_c[vc_c >= MIN_IND_OBS].index.tolist()
    c["ind_fe"] = assign_ind_fe(c, keep_c)
    chatgpt_main, ndum_c = run_ols(c)
    print(f"[ChatGPT] N={chatgpt_main['n']} coef={chatgpt_main['coef']:.6f} se={chatgpt_main['se']:.6f} "
          f"t={chatgpt_main['t']:.4f} p={chatgpt_main['p']:.6f} R2={chatgpt_main['r2']:.6f} "
          f"(行业虚拟变量 {ndum_c} 个)")

    # ---- (4) 安慰剂：合并样本统一确定行业 FE 分组 ----
    pl = pd.concat([build_sample(k) for k in PLACEBOS], axis=0)
    vc_all = pl["industry"].value_counts()
    keep_all = vc_all[vc_all >= MIN_IND_OBS].index.tolist()
    pl["ind_fe"] = assign_ind_fe(pl, keep_all)
    print(f"\n[安慰剂] 合并样本 {len(pl)} 行；合并样本中行业>=5 的组 {len(keep_all)} 个，"
          f"覆盖 {int(vc_all[vc_all >= MIN_IND_OBS].sum())} 行")

    placebo = {}
    for k in PLACEBOS:
        sub = pl[pl["event"] == k].copy()
        sub["ai_z"] = zscore(sub["log_ai"])          # 每个事件子样本内分别 z-score
        r, nd = run_ols(sub)
        placebo[EVENTS[k]] = {"coef": r["coef"], "p": r["p"]}
        print(f"  {EVENTS[k]}: N={r['n']} coef={r['coef']:.6f} se={r['se']:.6f} "
              f"t={r['t']:.4f} p={r['p']:.6f} R2={r['r2']:.6f}")

    # ---- 写出结果 ----
    results = {
        "gpt4_main": gpt4_main,
        "group_ttest": group_ttest,
        "chatgpt_main": {k: chatgpt_main[k] for k in ["n", "coef", "se", "t", "p"]},
        "placebo": placebo,
    }
    with open(f"{OUT}/results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n已写出 {OUT}/results.json")
    return results


if __name__ == "__main__":
    main()
