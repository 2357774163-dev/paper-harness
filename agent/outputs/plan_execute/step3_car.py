# -*- coding: utf-8 -*-
"""步骤3：估计市场模型并计算 CAR（事件研究）"""
import numpy as np
import pandas as pd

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

# ---------- 1. 读取数据 ----------
daily = pd.read_csv(f"{RAW}/stock_daily.csv.gz", parse_dates=["date"])
idx = pd.read_csv(f"{RAW}/index_000300.csv", parse_dates=["date"])
ind = pd.read_csv(f"{RAW}/industry_map.csv")
slist = pd.read_csv(f"{RAW}/stock_list.csv")

print("daily cols:", list(daily.columns))
print("index cols:", list(idx.columns))
print("industry cols:", list(ind.columns))
print("stock_list cols:", list(slist.columns))

# ---------- 2. 交易日对齐 ----------
dates = np.sort(daily["date"].unique())
dates = pd.DatetimeIndex(dates)
idx = idx[idx["date"].isin(dates)].sort_values("date").reset_index(drop=True)
print("aligned trading days:", len(dates), dates.min().date(), dates.max().date())

# 市场收益率
idx["rm"] = idx["close"].astype(float).pct_change()
rm = idx.set_index("date")["rm"]

# 个股收益率（后复权收盘价）
daily = daily.sort_values(["symbol", "date"])
daily["close"] = daily["close"].astype(float)
daily["ret"] = daily.groupby("symbol")["close"].pct_change()

# 宽表：date x symbol
ret_wide = daily.pivot(index="date", columns="symbol", values="ret")
ret_wide = ret_wide.reindex(dates)
print("ret_wide shape:", ret_wide.shape)

# ---------- 3. 公司池筛选 ----------
# 上市日期 <= 2021-09-01
date_col = [c for c in slist.columns if "date" in c.lower() or "上市" in c][0]
name_col = [c for c in slist.columns if "name" in c.lower() or "名称" in c][0]
sym_col = [c for c in slist.columns if "symbol" in c.lower() or "代码" in c][0]
print("stock_list key cols:", sym_col, name_col, date_col)

slist[date_col] = pd.to_datetime(slist[date_col])
pool = slist[slist[date_col] <= pd.Timestamp("2021-09-01")].copy()
print("after listing filter:", len(pool))

# 剔除 ST
st_mask = pool[name_col].astype(str).str.contains("ST", case=False, na=False)
print("ST count:", st_mask.sum())
pool = pool[~st_mask]

# 剔除金融行业
ind_cols = list(ind.columns)
print("industry sample:\n", ind.head(3))
ind_sym = [c for c in ind_cols if "symbol" in c.lower() or "代码" in c][0]
ind_name = [c for c in ind_cols if "industry" in c.lower() or "行业" in c][0]
fin = set(ind.loc[ind[ind_name].astype(str).str.contains("金融"), ind_sym])
print("financial count:", len(fin))
pool = pool[~pool[sym_col].isin(fin)]
print("final pool:", len(pool))

symbols = [s for s in pool[sym_col].tolist() if s in ret_wide.columns]
print("symbols with return data:", len(symbols))

R = ret_wide[symbols]
Rm = rm.reindex(dates)

# ---------- 4. 事件研究 ----------
def event_study(event_date, R, Rm, dates):
    ed = pd.Timestamp(event_date)
    pos = dates.get_indexer([ed])[0]
    if pos < 0:
        raise ValueError(f"event date {event_date} not a trading day")
    est_lo, est_hi = pos - 250, pos - 30
    est_idx = np.arange(max(est_lo, 0), est_hi + 1)
    est_dates = dates[est_idx]
    win_idx = np.arange(pos - 10, pos + 11)
    win_dates = dates[win_idx]

    # 估计窗口数据
    Re = R.loc[est_dates]
    Rme = Rm.loc[est_dates]

    # 逐股票 OLS
    n_obs = Re.notna().sum()
    valid_est = n_obs >= 120

    # 向量化 OLS: beta = cov/var, alpha = mean_y - beta*mean_x
    x = Rme.values
    Y = Re.values
    mask = ~np.isnan(Y) & ~np.isnan(x)[:, None]
    xm = np.where(mask, x[:, None], np.nan)
    n = mask.sum(axis=0).astype(float)
    sx = np.nansum(xm, axis=0)
    sy = np.nansum(Y, axis=0)
    sxx = np.nansum(xm * xm, axis=0)
    sxy = np.nansum(xm * Y, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        beta = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        alpha = (sy - beta * sx) / n
    beta = np.where(valid_est.values, beta, np.nan)
    alpha = np.where(valid_est.values, alpha, np.nan)

    # 事件窗口 AR
    Rw = R.loc[win_dates]
    Rmw = Rm.loc[win_dates].values
    AR = Rw.values - (alpha[None, :] + beta[None, :] * Rmw[:, None])
    AR = pd.DataFrame(AR, index=win_dates, columns=R.columns)

    out = {}
    for label, lo, hi, thr in [("car_m1p1", -1, 1, 3), ("car_m5p5", -5, 5, 9), ("car_m10p10", -10, 10, 16)]:
        sub = AR.iloc[10 + lo: 10 + hi + 1]
        cnt = sub.notna().sum()
        car = sub.sum(skipna=True)
        car = car.where(cnt >= thr, np.nan)
        out[label] = car
    res = pd.DataFrame(out)
    res["n_est"] = n_obs
    res["alpha"] = alpha
    res["beta"] = beta
    res["n_win_m5p5"] = AR.iloc[5:16].notna().sum()
    return res

all_car = {}
for key, d in EVENTS.items():
    r = event_study(d, R, Rm, dates)
    all_car[key] = r
    print(f"\n=== {key} {d} ===")
    print("valid CAR[-5,5]:", r["car_m5p5"].notna().sum(),
          "| CAR[-1,1]:", r["car_m1p1"].notna().sum(),
          "| CAR[-10,10]:", r["car_m10p10"].notna().sum())
    print("mean CAR[-5,5]: %.6f" % r["car_m5p5"].mean())

# 保存
for key, r in all_car.items():
    r.to_csv(f"{OUT}/car_{key}.csv")
print("\nsaved car_*.csv")
