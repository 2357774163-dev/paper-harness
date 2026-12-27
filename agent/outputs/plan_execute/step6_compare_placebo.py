# -*- coding: utf-8 -*-
"""步骤6：对比事件（ChatGPT）主回归 + 四个安慰剂日期的合并样本回归"""
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm

RAW = "data/raw"
OUT = "agent/outputs/plan_execute"

EVENTS = {
    "gpt4": "2023-03-15",
    "chatgpt": "2022-11-30",
    "placebo_1": "2022-06-15",
    "placebo_2": "2022-08-17",
    "placebo_3": "2022-09-15",
    "placebo_4": "2022-10-19",
}
PLACEBOS = ["placebo_1", "placebo_2", "placebo_3", "placebo_4"]
CONTROLS = ["size", "turn", "vol", "mom", "beta"]

# ---------- 1. 基础数据 ----------
daily = pd.read_csv(f"{RAW}/stock_daily.csv.gz", parse_dates=["date"])
idx = pd.read_csv(f"{RAW}/index_000300.csv", parse_dates=["date"])
ind = pd.read_csv(f"{RAW}/industry_map.csv")
slist = pd.read_csv(f"{RAW}/stock_list.csv")
ai = pd.read_csv("data/processed/ai_exposure.csv")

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

# ---------- 2. 公司池 ----------
slist["list_date"] = pd.to_datetime(slist["list_date"])
pool = slist[slist["list_date"] <= pd.Timestamp("2021-09-01")].copy()
pool = pool[~pool["name"].astype(str).str.contains("ST", case=False, na=False)]
fin = set(ind.loc[ind["industry"].astype(str).str.contains("金融"), "symbol"])
pool = pool[~pool["symbol"].isin(fin)]
pool_syms = [s for s in pool["symbol"].tolist() if s in ret_wide.columns]
print("pool size:", len(pool_syms))

# ---------- 3. AI 暴露度 ----------
ai = ai[["symbol", "ai_exposure_broad"]].copy()
ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
ai = ai.set_index("symbol")

indmap = ind.drop_duplicates("symbol").set_index("symbol")["industry"]


# ---------- 4. 事件变量（控制变量 + beta） ----------
def event_vars(event_date):
    ed = pd.Timestamp(event_date)
    pos = dates.get_indexer([ed])[0]
    est_idx = np.arange(max(pos - 250, 0), pos - 30 + 1)
    est_dates = dates[est_idx]
    prev_date = dates[pos - 1]

    Re = ret_wide.loc[est_dates]
    x = rm.loc[est_dates].values
    Y = Re.values
    mask = ~np.isnan(Y) & ~np.isnan(x)[:, None]
    n = mask.sum(axis=0).astype(float)
    xm = np.where(mask, x[:, None], np.nan)
    sx = np.nansum(xm, axis=0); sy = np.nansum(Y, axis=0)
    sxx = np.nansum(xm * xm, axis=0); sxy = np.nansum(xm * Y, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        beta = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    beta = np.where(n >= 120, beta, np.nan)

    df = pd.DataFrame(index=Re.columns)
    df["beta"] = beta
    df["vol"] = Re.std(ddof=1).values
    df["turn"] = turn_wide.loc[est_dates].mean().values
    df["mom"] = ((1 + Re).prod() - 1).values
    a = amt_wide.loc[prev_date].astype(float)
    t = turn_wide.loc[prev_date].astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        df["size"] = np.log(a / t).reindex(df.index).values
    return df


def build_sample(key):
    """构造某事件日的回归样本（含 CAR[-5,5]、log_ai、控制变量、行业）"""
    car = pd.read_csv(f"{OUT}/car_{key}.csv", index_col=0)
    car.index.name = "symbol"
    df = event_vars(EVENTS[key]).join(car[["car_m5p5"]], how="inner")
    df = df.join(ai[["log_ai"]], how="inner")
    df = df.dropna(subset=["car_m5p5", "log_ai"] + CONTROLS).copy()
    df["industry"] = df.index.map(indmap).fillna("未知")
    df["event"] = key
    return df


def run_ols(df, fe_col="ind_fe"):
    """CAR[-5,5] ~ ai_z + controls + 行业FE，HC1"""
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


# ---------- 5. ChatGPT 对比事件 ----------
ch = build_sample("chatgpt")
ch["ai_z"] = (ch["log_ai"] - ch["log_ai"].mean()) / ch["log_ai"].std(ddof=1)
vc = ch["industry"].value_counts()
keep = vc[vc >= 5].index.tolist()
ch["ind_fe"] = np.where(ch["industry"].isin(keep), ch["industry"], "其他")
print("\n=== ChatGPT 事件 ===")
print("N =", len(ch), "| industries >=5:", len(keep))
print(ch["ind_fe"].value_counts().to_string())
ch_res, ndum = run_ols(ch)
print("chatgpt: N=%d coef=%.6f se=%.6f t=%.4f p=%.6f R2=%.6f (dummies=%d)"
      % (ch_res["n"], ch_res["coef"], ch_res["se"], ch_res["t"], ch_res["p"], ch_res["r2"], ndum))

# ---------- 6. 安慰剂：纵向合并后统一确定行业 FE 分组 ----------
pl = pd.concat([build_sample(k) for k in PLACEBOS], axis=0)
print("\n=== 安慰剂合并样本 ===")
print("total rows:", len(pl))
print(pl["event"].value_counts().to_string())

vc_all = pl["industry"].value_counts()
keep_all = vc_all[vc_all >= 5].index.tolist()
print("industries >=5 in pooled sample:", len(keep_all), "| covered obs:", vc_all[vc_all >= 5].sum())
pl["ind_fe"] = np.where(pl["industry"].isin(keep_all), pl["industry"], "其他")
print(pl["ind_fe"].value_counts().to_string())

placebo_out = {}
for k in PLACEBOS:
    sub = pl[pl["event"] == k].copy()
    sub["ai_z"] = (sub["log_ai"] - sub["log_ai"].mean()) / sub["log_ai"].std(ddof=1)
    r, nd = run_ols(sub)
    placebo_out[EVENTS[k]] = {"coef": r["coef"], "p": r["p"]}
    print("%s: N=%d coef=%.6f se=%.6f t=%.4f p=%.6f R2=%.6f (dummies=%d)"
          % (EVENTS[k], r["n"], r["coef"], r["se"], r["t"], r["p"], r["r2"], nd))

# 稳健性：每个子样本内重新判定行业 FE（对照）
print("\n[对照] 各子样本内单独判定行业 FE：")
for k in PLACEBOS:
    sub = pl[pl["event"] == k].copy()
    sub["ai_z"] = (sub["log_ai"] - sub["log_ai"].mean()) / sub["log_ai"].std(ddof=1)
    v = sub["industry"].value_counts()
    kp = v[v >= 5].index.tolist()
    sub["ind_fe2"] = np.where(sub["industry"].isin(kp), sub["industry"], "其他")
    r, nd = run_ols(sub, "ind_fe2")
    print("  %s: coef=%.6f p=%.6f (dummies=%d)" % (EVENTS[k], r["coef"], r["p"], nd))

with open(f"{OUT}/step6_results.json", "w") as f:
    json.dump({"chatgpt_main": ch_res, "placebo": placebo_out}, f, indent=2)
print("\nsaved step6_results.json")
