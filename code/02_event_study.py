"""02 事件研究：市场模型估计 AR / CAR。

事件日：2022-11-30（ChatGPT 发布）；稳健性：2023-03-15（GPT-4 发布）与若干安慰剂日期。
输出：data/processed/event_study_*.csv
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)

EST_START, EST_END = -250, -30
MIN_EST = 120
WINDOWS = {"m1p1": (-1, 1), "m5p5": (-5, 5), "m10p10": (-10, 10)}
MIN_DAYS = {"m1p1": 3, "m5p5": 9, "m10p10": 16}
PLACEBO_DATES = ["2022-06-15", "2022-08-17", "2022-09-15", "2022-10-19"]


def load_data():
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["rm"] = idx["close"].pct_change()
    return daily, idx


def event_study(daily: pd.DataFrame, idx: pd.DataFrame, event_date: str, event_name: str) -> pd.DataFrame:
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
        resid = r - (alpha + beta * m)
        ss_tot = ((r - r.mean()) ** 2).sum()
        r2 = 1 - (resid ** 2).sum() / ss_tot if ss_tot > 0 else np.nan

        gwin = g[g["date"].isin(all_win)].copy()
        gwin["ar"] = gwin["ret"] - (alpha + beta * gwin["rm"])
        ar_map = dict(zip(gwin["date"], gwin["ar"]))

        rec = {
            "symbol": sym,
            "alpha": alpha,
            "beta": beta,
            "r2": r2,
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
    out["event"] = event_name
    out["event_date"] = event_date
    return out


def main():
    daily, idx = load_data()
    print("daily rows:", len(daily), "stocks:", daily["symbol"].nunique())

    names = pd.read_csv(RAW / "stock_list.csv")[["symbol", "code", "name"]]

    main_df = event_study(daily, idx, "2022-11-30", "chatgpt")
    main_df = main_df.merge(names, on="symbol", how="left")
    main_df.to_csv(PROC / "event_study_chatgpt.csv", index=False, encoding="utf-8-sig")
    print("chatgpt:", len(main_df), "valid CAR[-5,5]:", main_df["car_m5p5"].notna().sum())

    gpt4 = event_study(daily, idx, "2023-03-15", "gpt4")
    gpt4 = gpt4.merge(names, on="symbol", how="left")
    gpt4.to_csv(PROC / "event_study_gpt4.csv", index=False, encoding="utf-8-sig")
    print("gpt4:", len(gpt4), "valid CAR[-5,5]:", gpt4["car_m5p5"].notna().sum())

    plac = []
    for d in PLACEBO_DATES:
        p = event_study(daily, idx, d, f"placebo_{d}")
        p = p.merge(names, on="symbol", how="left")
        plac.append(p)
    placebo = pd.concat(plac, ignore_index=True)
    placebo.to_csv(PROC / "event_study_placebo.csv", index=False, encoding="utf-8-sig")
    print("placebo:", len(placebo))


if __name__ == "__main__":
    main()
