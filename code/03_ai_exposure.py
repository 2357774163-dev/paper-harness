"""03 构造 AI 暴露度指标：下载 2021 年年报 PDF，统计 AI 关键词词频。

样本：2021 年末流通市值前 N 的非金融 A 股（N=300）。
输出：data/processed/ai_exposure.csv
"""
import io
import re
import time
import requests
import numpy as np
import pandas as pd
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from pypdf import PdfReader
import akshare as ak

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)
LOG = ROOT / "logs" / "fetch_ai_exposure.log"
LOG.parent.mkdir(parents=True, exist_ok=True)

TOP_N = 300
AI_CORE = [
    "人工智能", "大模型", "大语言模型", "机器学习", "深度学习", "神经网络",
    "自然语言处理", "计算机视觉", "语音识别", "知识图谱", "生成式", "AIGC",
    "ChatGPT", "预训练模型",
]
AI_BROAD_EXTRA = [
    "智能驾驶", "自动驾驶", "智能客服", "智能机器人", "智能制造", "智能算法",
    "AI", "算法",
]
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}


def log(msg: str):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def select_top_stocks() -> pd.DataFrame:
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    stocks = pd.read_csv(RAW / "stock_list.csv", dtype={"code": str})
    stocks["code"] = stocks["code"].str.zfill(6)
    ind = pd.read_csv(RAW / "industry_map.csv")
    stocks = stocks.merge(ind, on="symbol", how="left")
    # 剔除金融行业（新浪行业分类 + 名称关键词）
    stocks = stocks[stocks["industry"] != "金融行业"]
    fin_kw = "银行|证券|保险|信托|期货|租赁|金控|金融|人寿|人保|太保|财险"
    stocks = stocks[~stocks["name"].astype(str).str.contains(fin_kw, regex=True, na=False)]

    d = daily[daily["date"] <= "2021-12-31"].sort_values("date")
    last = d.groupby("symbol").tail(1).copy()
    last["mcap"] = last["amount"] / last["turnover"].replace(0, np.nan)
    last = last.dropna(subset=["mcap"]).sort_values("mcap", ascending=False)
    top = last[["symbol", "mcap"]].merge(stocks[["symbol", "code", "name"]], on="symbol", how="inner")
    return top.head(TOP_N).reset_index(drop=True)


def find_report(code: str):
    """返回 (标题, announcementId, 日期)；找不到返回 None。"""
    try:
        df = ak.stock_zh_a_disclosure_report_cninfo(
            symbol=code, market="沪深京", category="年报",
            start_date="20220301", end_date="20220630",
        )
    except Exception:
        return None
    if df is None or len(df) == 0:
        return None
    t = df["公告标题"].astype(str)
    mask = t.str.contains("年度报告") & ~t.str.contains("摘要|英文|取消|提示|更正|补充|说明")
    sub = df[mask]
    if len(sub) == 0:
        return None
    row = sub.iloc[0]
    link = str(row["公告链接"])
    m_aid = re.search(r"announcementId=(\d+)", link)
    m_date = re.search(r"announcementTime=([\d-]+)", link)
    if not m_aid or not m_date:
        return None
    return str(row["公告标题"]), m_aid.group(1), m_date.group(1)


def process_one(symbol: str, code: str, name: str):
    info = find_report(code)
    if info is None:
        return {"symbol": symbol, "code": code, "name": name, "status": "no_report"}
    title, aid, date = info
    url = f"http://static.cninfo.com.cn/finalpage/{date}/{aid}.PDF"
    content = None
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=90)
            if r.status_code == 200 and len(r.content) > 10000:
                content = r.content
                break
        except Exception:
            time.sleep(2)
    if content is None:
        return {"symbol": symbol, "code": code, "name": name, "status": "download_failed",
                "ann_title": title, "ann_date": date}

    try:
        reader = PdfReader(io.BytesIO(content))
        total_chars = 0
        core_counts = {k: 0 for k in AI_CORE}
        broad_extra = {k: 0 for k in AI_BROAD_EXTRA}
        for page in reader.pages:
            txt = page.extract_text() or ""
            total_chars += len(txt)
            for k in AI_CORE:
                core_counts[k] += txt.count(k)
            for k in AI_BROAD_EXTRA:
                if k == "AI":
                    broad_extra[k] += len(re.findall(r"(?<![A-Za-z])AI(?![A-Za-z])", txt))
                else:
                    broad_extra[k] += txt.count(k)
    except Exception as e:
        return {"symbol": symbol, "code": code, "name": name, "status": f"parse_failed:{type(e).__name__}",
                "ann_title": title, "ann_date": date}

    core_total = sum(core_counts.values())
    broad_total = core_total + sum(broad_extra.values())
    rec = {
        "symbol": symbol, "code": code, "name": name, "status": "ok",
        "ann_title": title, "ann_date": date,
        "pages": len(reader.pages), "total_chars": total_chars,
        "ai_core_count": core_total, "ai_broad_count": broad_total,
        "ai_exposure": core_total / total_chars * 10000 if total_chars > 0 else np.nan,
        "ai_exposure_broad": broad_total / total_chars * 10000 if total_chars > 0 else np.nan,
    }
    for k, v in core_counts.items():
        rec[f"kw_{k}"] = v
    return rec


def main():
    log("start select top stocks")
    top = select_top_stocks()
    log(f"top {len(top)} stocks by 2021-12-31 float mcap; first: {top['name'].head(5).tolist()}")
    # 缓存：支持断点续跑
    out_path = PROC / "ai_exposure.csv"
    done = {}
    if out_path.exists():
        old = pd.read_csv(out_path)
        for _, r in old.iterrows():
            if r.get("status") == "ok":
                done[r["symbol"]] = r.to_dict()
    todo = top[~top["symbol"].isin(done.keys())]
    log(f"todo: {len(todo)} (cached ok: {len(done)})")

    results = list(done.values())
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(process_one, r.symbol, r.code, r.name): r.symbol for r in todo.itertuples()}
        for i, fut in enumerate(as_completed(futs), 1):
            try:
                rec = fut.result()
            except Exception as e:
                rec = {"symbol": futs[fut], "status": f"error:{type(e).__name__}"}
            results.append(rec)
            if i % 20 == 0:
                ok = sum(1 for x in results if x.get("status") == "ok")
                log(f"progress {i}/{len(todo)} ok={ok} elapsed={time.time()-t0:.0f}s")
            pd.DataFrame(results).to_csv(out_path, index=False, encoding="utf-8-sig")

    df = pd.DataFrame(results)
    df.to_csv(out_path, index=False, encoding="utf-8-sig")
    log(f"done total={len(df)} ok={(df['status']=='ok').sum()}")


if __name__ == "__main__":
    main()
