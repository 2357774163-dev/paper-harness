"""00 抓取新浪行业分类，生成 symbol -> industry 映射。

输出：data/raw/industry_map.csv
"""
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import akshare as ak
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)


def fetch_sector(label: str, name: str):
    try:
        df = ak.stock_sector_detail(sector=label)
        if df is None or len(df) == 0:
            return []
        return [{"symbol": s, "industry": name} for s in df["symbol"].astype(str)]
    except Exception:
        return []


def main():
    sp = ak.stock_sector_spot(indicator="新浪行业")
    sectors = [(r.label, r.板块) for r in sp.itertuples()]
    rows = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for res in ex.map(lambda x: fetch_sector(*x), sectors):
            rows.extend(res)
    df = pd.DataFrame(rows).drop_duplicates(subset=["symbol"], keep="first")
    df.to_csv(RAW / "industry_map.csv", index=False, encoding="utf-8-sig")
    print("sectors:", len(sectors), "stocks:", len(df))
    print(df["industry"].value_counts().head(8).to_string())


if __name__ == "__main__":
    main()
