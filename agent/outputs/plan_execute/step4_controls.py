# -*- coding: utf-8 -*-
"""步骤4：构造 AI 暴露度（ln(1+x) + z-score）与控制变量，检查缺失，确定行业 FE 分组"""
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
ai = ai[["symbol", "ai_exposure_broad", "ai_exposure", "status"]].copy()
ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
print("ai rows:", len(ai), "| log_ai notna:", ai["log_ai"].notna().sum())
print("log_ai mean %.4f median %.4f max %.4f" % (ai["log_ai"].mean(), ai["log_ai"].median(), ai["log_ai"].max()))

# ---------- 4. 事件相关变量 ----------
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
    df["vol"] = Re.std(ddof=1).values                      # 估计窗口日收益标准差
    df["turn"] = turn_wide.loc[est_dates].mean().values     # 估计窗口日均换手率
    df["mom"] = ((1 + Re).prod() - 1).values                # 估计窗口累计收益
    # 规模：ln(事件前一日成交额 / 换手率)
    a = amt_wide.loc[prev_date].astype(float)
    t = turn_wide.loc[prev_date].astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        size = np.log(a / t)
    df["size"] = size.reindex(df.index).values
    df["n_est"] = n
    return df

ev = {k: event_vars(d) for k, d in EVENTS.items()}

# ---------- 5. 回归样本（GPT-4 主回归） ----------
car_gpt4 = pd.read_csv(f"{OUT}/car_gpt4.csv", index_col=0)
car_gpt4.index.name = "symbol"
base = ev["gpt4"].join(car_gpt4[["car_m5p5", "car_m1p1", "car_m10p10"]], how="inner")
base = base.join(ai.set_index("symbol")[["log_ai", "ai_exposure_broad"]], how="inner")
print("\nmerged with ai:", len(base))
print("missing counts:\n", base[["car_m5p5", "log_ai", "size", "turn", "vol", "mom", "beta"]].isna().sum())

reg = base.dropna(subset=["car_m5p5", "log_ai", "size", "turn", "vol", "mom", "beta"]).copy()
print("regression sample N:", len(reg))

# 标准化 AI 暴露度（回归样本内 z-score）
reg["ai_z"] = (reg["log_ai"] - reg["log_ai"].mean()) / reg["log_ai"].std(ddof=1)
print("ai_z mean %.6f sd %.6f" % (reg["ai_z"].mean(), reg["ai_z"].std(ddof=1)))

# 行业
indmap = ind.drop_duplicates("symbol").set_index("symbol")["industry"]
reg["industry"] = reg.index.map(indmap).fillna("未知")
vc = reg["industry"].value_counts()
print("\nindustry counts (top):\n", vc.head(15))
keep = vc[vc >= 5].index.tolist()
print("industries with >=5 obs:", len(keep), "| covered obs:", vc[vc >= 5].sum())
reg["ind_fe"] = np.where(reg["industry"].isin(keep), reg["industry"], "其他")
print(reg["ind_fe"].value_counts().to_string())

# 描述性统计（对照论文表1）
desc = reg[["car_m5p5", "ai_exposure_broad", "size", "turn", "vol", "mom", "beta"]].describe().T
print("\ndescriptive stats:\n", desc[["mean", "std", "min", "50%", "max"]].round(4).to_string())

reg.to_csv(f"{OUT}/reg_sample_gpt4.csv")
print("\nsaved reg_sample_gpt4.csv")
