"""步骤 3：构造 AI 暴露度与控制变量，产出回归用面板数据。

输出：
  agent/outputs/plan_execute/panel_gpt4.csv
  agent/outputs/plan_execute/panel_chatgpt.csv
  agent/outputs/plan_execute/panel_placebo.csv
  agent/outputs/plan_execute/event_study_all.csv
"""
import numpy as np
import pandas as pd

OUT = "agent/outputs/plan_execute/"
EVENTS = {
    "gpt4": "2023-03-15",
    "chatgpt": "2022-11-30",
    "p1": "2022-06-15",
    "p2": "2022-08-17",
    "p3": "2022-09-15",
    "p4": "2022-10-19",
}
EST_LO, EST_HI = -250, -30
MIN_OBS = 120
WINDOWS = {"car_m1p1": (-1, 1), "car_m5p5": (-5, 5), "car_m10p10": (-10, 10)}


def load_data():
    daily = pd.read_csv("data/raw/stock_daily.csv.gz",
                        usecols=["date", "close", "turnover", "amount", "symbol"])
    daily["date"] = pd.to_datetime(daily["date"])
    daily = daily.sort_values(["symbol", "date"]).reset_index(drop=True)

    idx = pd.read_csv("data/raw/index_000300.csv", usecols=["date", "close"])
    idx["date"] = pd.to_datetime(idx["date"])
    idx = idx.sort_values("date").reset_index(drop=True)
    idx["rm"] = idx["close"].pct_change()

    ind = pd.read_csv("data/raw/industry_map.csv")
    slist = pd.read_csv("data/raw/stock_list.csv")
    ai = pd.read_csv("data/processed/ai_exposure.csv")
    return daily, idx, ind, slist, ai


def build_returns(daily, idx):
    """个股日收益（后复权收盘价 pct_change）与市场收益对齐。"""
    daily["ret"] = daily.groupby("symbol")["close"].pct_change()
    m = idx[["date", "rm"]]
    daily = daily.merge(m, on="date", how="left")
    return daily


def event_study(daily, event_date):
    """对单个事件日，用 [-250,-30] 窗口估计市场模型，计算 AR/CAR 与控制变量。"""
    dates = np.sort(daily["date"].unique())
    pos = np.searchsorted(dates, np.datetime64(event_date))
    if pos >= len(dates) or dates[pos] != np.datetime64(event_date):
        raise ValueError(f"事件日 {event_date} 不在交易日历中")
    e = pos  # 事件日索引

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
        beta_hat, *_ = np.linalg.lstsq(X, y, rcond=None)
        alpha, beta = beta_hat[0], beta_hat[1]
        rows.append({
            "symbol": sym,
            "alpha": alpha,
            "beta": beta,
            "n_est": n,
            "turnover_mean": g["turnover"].mean(),
            "vol": y.std(ddof=1),
            "momentum": float(np.prod(1.0 + y) - 1.0),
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

    # 规模：ln(事件前一日成交额 / 换手率)
    prev_date = dates[e - 1]
    prev = daily[daily["date"] == prev_date][["symbol", "amount", "turnover"]].copy()
    prev["size"] = np.log(prev["amount"] / prev["turnover"])
    prev = prev[["symbol", "size"]]

    out = est_stats.merge(car, on="symbol", how="left").merge(prev, on="symbol", how="left")
    out["event_date"] = event_date
    return out


def main():
    daily, idx, ind, slist, ai = load_data()
    daily = build_returns(daily, idx)

    # ---- 样本筛选 ----
    # 1) 2021-09-01 前上市
    slist["list_date"] = pd.to_datetime(slist["list_date"])
    listed = set(slist.loc[slist["list_date"] < "2021-09-01", "symbol"])
    # 2) 剔除 ST（名称含 ST）
    st = set(slist.loc[slist["name"].astype(str).str.contains("ST", case=False, na=False), "symbol"])
    # 3) 剔除金融行业
    fin = set(ind.loc[ind["industry"] == "金融行业", "symbol"])
    # 4) 有 AI 暴露度（宽口径非缺失）
    ai_ok = ai.loc[ai["ai_exposure_broad"].notna(), ["symbol", "ai_exposure", "ai_exposure_broad"]].copy()
    ai_ok["ln_ai_broad"] = np.log1p(ai_ok["ai_exposure_broad"])
    ai_ok["ln_ai_core"] = np.log1p(ai_ok["ai_exposure"])

    universe = listed - st - fin
    print(f"上市<2021-09-01: {len(listed)}, ST: {len(st)}, 金融: {len(fin)}, 事件研究样本: {len(universe)}")
    print(f"AI 暴露度非缺失: {len(ai_ok)}")

    # ---- 各事件日事件研究 ----
    all_ev = []
    for key, d in EVENTS.items():
        ev = event_study(daily, d)
        ev["event_key"] = key
        all_ev.append(ev)
        print(f"{key} {d}: 有效市场模型估计 {len(ev)} 只, CAR[-5,5] 非缺失 {ev['car_m5p5'].notna().sum()}")
    allev = pd.concat(all_ev, ignore_index=True)
    allev.to_csv(OUT + "event_study_all.csv", index=False)

    # ---- 回归样本：事件研究样本 ∩ AI 暴露度 ∩ 控制变量不缺失 ----
    def make_panel(key):
        ev = allev[allev["event_key"] == key].copy()
        ev = ev[ev["symbol"].isin(universe)]
        p = ev.merge(ai_ok, on="symbol", how="inner")
        p = p.merge(ind, on="symbol", how="left")
        p["industry"] = p["industry"].fillna("其他")
        p = p.dropna(subset=["car_m5p5", "size", "turnover_mean", "vol", "momentum", "beta"])
        return p.reset_index(drop=True)

    def add_fe(p, min_obs=5):
        """行业 FE：观测数 >= min_obs 的行业单独设虚拟变量，其余归入'其他'。"""
        vc = p["industry"].value_counts()
        keep = set(vc[vc >= min_obs].index)
        p["ind_fe"] = np.where(p["industry"].isin(keep), p["industry"], "其他")
        return p

    def zscore(p, col="ln_ai_broad"):
        p["ai_z"] = (p[col] - p[col].mean()) / p[col].std(ddof=1)
        return p

    # GPT-4 主回归面板
    g = make_panel("gpt4")
    g = add_fe(g)
    g = zscore(g)
    g.to_csv(OUT + "panel_gpt4.csv", index=False)
    print("\nGPT-4 回归样本 N =", len(g))
    print("行业 FE 组数:", g["ind_fe"].nunique(), "| 归入其他:", (g["ind_fe"] == "其他").sum())
    print(g[["car_m5p5", "ai_exposure_broad", "ln_ai_broad", "ai_z", "size",
             "turnover_mean", "vol", "momentum", "beta"]].describe().T[["mean", "std", "min", "50%", "max"]])

    # ChatGPT 对比事件面板
    c = make_panel("chatgpt")
    c = add_fe(c)
    c = zscore(c)
    c.to_csv(OUT + "panel_chatgpt.csv", index=False)
    print("\nChatGPT 回归样本 N =", len(c), "| 行业 FE 组数:", c["ind_fe"].nunique())

    # 安慰剂：4 个事件日纵向合并，统一确定行业 FE 分组；AI 暴露度在各子样本内分别 z-score
    pl = pd.concat([make_panel(k) for k in ["p1", "p2", "p3", "p4"]], ignore_index=True)
    pl = add_fe(pl)  # 在合并样本中统一确定
    pl["ai_z"] = pl.groupby("event_key")["ln_ai_broad"].transform(
        lambda s: (s - s.mean()) / s.std(ddof=1))
    pl.to_csv(OUT + "panel_placebo.csv", index=False)
    print("\n安慰剂合并样本 N =", len(pl), "| 各事件 N:",
          pl["event_key"].value_counts().to_dict())
    print("安慰剂行业 FE 组数:", pl["ind_fe"].nunique(), "| 归入其他:", (pl["ind_fe"] == "其他").sum())


if __name__ == "__main__":
    main()
