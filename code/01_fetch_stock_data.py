"""01 抓取 A 股日行情（新浪公开接口）与沪深300指数行情。

输出:
  data/raw/stock_list.csv      股票列表（代码、名称、上市日期）
  data/raw/stock_daily.csv.gz  个股日行情（后复权）
  data/raw/index_000300.csv    沪深300指数日行情
"""
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import akshare as ak
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
LOG = ROOT / "logs" / "fetch_stock.log"
LOG.parent.mkdir(parents=True, exist_ok=True)

START = "20210901"
END = "20230430"
LIST_BEFORE = "20210901"


def log(msg: str):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def build_stock_list() -> pd.DataFrame:
    sh = ak.stock_info_sh_name_code()
    sh = pd.DataFrame({
        "code": sh["证券代码"].astype(str).str.zfill(6),
        "name": sh["证券简称"].astype(str),
        "list_date": pd.to_datetime(sh["上市日期"], errors="coerce"),
        "exchange": "sh",
    })
    sz = ak.stock_info_sz_name_code()
    sz = pd.DataFrame({
        "code": sz["A股代码"].astype(str).str.zfill(6),
        "name": sz["A股简称"].astype(str),
        "list_date": pd.to_datetime(sz["A股上市日期"], errors="coerce"),
        "exchange": "sz",
    })
    df = pd.concat([sh, sz], ignore_index=True)
    df["symbol"] = df["exchange"] + df["code"]
    df = df[df["list_date"] < pd.Timestamp(LIST_BEFORE)]
    # 剔除 ST / 退市
    df = df[~df["name"].str.contains("ST|退", regex=True, na=False)]
    # 剔除金融行业（按名称关键词，近似处理）
    fin_kw = "银行|证券|保险|信托|期货|租赁|金控|金融"
    df = df[~df["name"].str.contains(fin_kw, regex=True, na=False)]
    return df.reset_index(drop=True)


def fetch_one(symbol: str):
    try:
        # 腾讯接口不使用 mini_racer，多线程稳定
        df = ak.stock_zh_a_hist_tx(
            symbol=symbol, start_date=START, end_date=END, adjust="hfq"
        )
        if df is None or len(df) == 0:
            return symbol, None
        df["symbol"] = symbol
        return symbol, df
    except Exception:
        return symbol, None


def main():
    log("start build stock list")
    stocks = build_stock_list()
    stocks.to_csv(RAW / "stock_list.csv", index=False, encoding="utf-8-sig")
    log(f"stock list: {len(stocks)} stocks (listed before {LIST_BEFORE}, non-ST, non-financial)")

    symbols = stocks["symbol"].tolist()
    frames, failed = [], []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(fetch_one, s): s for s in symbols}
        for i, fut in enumerate(as_completed(futs), 1):
            sym, df = fut.result()
            if df is None:
                failed.append(sym)
            else:
                frames.append(df)
            if i % 500 == 0:
                log(f"fetched {i}/{len(symbols)} ok={len(frames)} fail={len(failed)} elapsed={time.time()-t0:.0f}s")

    if frames:
        all_df = pd.concat(frames, ignore_index=True)
        all_df.to_csv(RAW / "stock_daily.csv.gz", index=False, compression="gzip")
        log(f"saved stock_daily.csv.gz rows={len(all_df)} stocks={all_df['symbol'].nunique()}")
    if failed:
        pd.Series(failed, name="symbol").to_csv(RAW / "failed_symbols.csv", index=False)
        log(f"failed: {len(failed)}")

    idx = ak.index_zh_daily_sina(symbol="sh000300")
    idx["date"] = pd.to_datetime(idx["date"])
    idx = idx[(idx["date"] >= pd.Timestamp("2021-09-01")) & (idx["date"] <= pd.Timestamp("2023-05-15"))]
    idx.to_csv(RAW / "index_000300.csv", index=False, encoding="utf-8-sig")
    log(f"saved index_000300.csv rows={len(idx)}")
    log("done")


if __name__ == "__main__":
    main()
