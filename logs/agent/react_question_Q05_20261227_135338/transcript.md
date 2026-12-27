# Harness 对话记录：react / question_Q05

- 时间：2026-12-27T13:53:38
- harness：`react`
- task：`question_Q05`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：AI 暴露度指标的核心口径包含多少个关键词？宽口径共多少个关键词？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

### [2] 系统提示（react）

```text
你是一名严谨的金融计量研究助手，在给定的本地工作区里完成实证任务。
你可以使用工具：list_files / read_file / write_file / grep_text / run_python。
工作方式（务必遵守）：
1. 先看规范与数据字段，但探查要克制：了解字段/口径后立即动手写代码，不要反复核对同一件事。
2. 正确姿势是「写脚本 → 运行脚本 → 读输出」：用 write_file 写出完整可复现脚本（可先写主体、再分块补全），
   再用 run_python 运行它（如 `import subprocess,sys; print(subprocess.run([sys.executable,'xxx.py'],capture_output=True,text=True).stdout)`）。
   每次 run_python 都应推进任务，禁止重复执行相同或近似的探查代码。
3. 不要臆造数字：所有数字必须由你运行代码得到；不要把论文正文中的数字直接当作自己的计算结果。
4. write_file 必须填相对路径；单个文件内容过长时拆成多次小块写入，避免参数被截断。
5. 结果必须写入任务指定的 results.json，然后读取它确认内容。
6. 全部完成后停止调用工具，用简洁中文给出最终答案，必须包含任务要求的关键数字。
```

## [3] 助手

我先查看工作区，找到论文和数据。

- 工具调用 `list_files`：

```json
{"path": "."}
```

- 工具调用 `grep_text`：

```json
{"pattern": "暴露度|exposure"}
```

### [4] 工具返回 `list_files`

```text
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
FILE README.md  (7537 bytes)
DIR  agent
DIR  code
DIR  data
DIR  logs
DIR  paper
FILE results.json  (385 bytes)
```

### [5] 工具返回 `grep_text`

```text
README.md:8: - **研究想法（IDEA）**：以 GPT-4 发布（2023-03-15）作为外生冲击，基于 2021 年年报文本自建 A 股上市公司 AI 暴露度指标，检验市场对生成式 AI 的"赋能 vs 替代"定价，并对比 ChatGPT 首次发布（2022-11-30）的定价差异。
README.md:11: - GPT-4 事件主回归（含控制变量与行业固定效应，N=296）：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003），[-5,5] 窗口 CAR 提高约 2.15 个百分点/标准差。
README.md:25: .venv/bin/python code/03_ai_exposure.py
README.md:52: 两套 harness 在同一任务书下，从原始数据（`data/raw/` + `data/processed/ai_exposure.csv`）独立编写代码复现 26 项数字：
agent/outputs/plan_execute/reg_sample_gpt4.csv:1: symbol,beta,vol,turn,mom,size,n_est,car_m5p5,car_m1p1,car_m10p10,log_ai,ai_exposure_broad,ai_z,industry,ind_fe
agent/outputs/plan_execute/reproduce.py:5: 从原始数据（data/raw/*、data/processed/ai_exposure.csv）出发，独立完成：
agent/outputs/plan_execute/reproduce.py:8: 3) AI 暴露度（ln(1+x) 后回归样本内 z-score）与控制变量（规模/换手率/波动率/动量/Beta）
agent/outputs/plan_execute/reproduce.py:10: 5) 按未标准化 log AI 暴露度中位数的分组 Welch t 检验
agent/outputs/plan_execute/reproduce.py:59: ai = pd.read_csv(f"{PROCESSED}/ai_exposure.csv")
agent/outputs/plan_execute/reproduce.py:218: # ---- AI 暴露度 ----
agent/outputs/plan_execute/reproduce.py:219: ai = ai[["symbol", "ai_exposure_broad"]].copy()
agent/outputs/plan_execute/reproduce.py:220: ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
agent/outputs/plan_execute/step4_controls.py:2: """步骤4：构造 AI 暴露度（ln(1+x) + z-score）与控制变量，检查缺失，确定行业 FE 分组"""
agent/outputs/plan_execute/step4_controls.py:23: ai = pd.read_csv("data/processed/ai_exposure.csv")
agent/outputs/plan_execute/step4_controls.py:46: # ---------- 3. AI 暴露度 ----------
agent/outputs/plan_execute/step4_controls.py:47: ai = ai[["symbol", "ai_exposure_broad", "ai_exposure", "status"]].copy()
agent/outputs/plan_execute/step4_controls.py:48: ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
agent/outputs/plan_execute/step4_controls.py:92: base = base.join(ai.set_index("symbol")[["log_ai", "ai_exposure_broad"]], how="inner")
agent/outputs/plan_execute/step4_controls.py:99: # 标准化 AI 暴露度（回归样本内 z-score）
agent/outputs/plan_execute/step4_controls.py:114: desc = reg[["car_m5p5", "ai_exposure_broad", "size", "turn", "vol", "mom", "beta"]].describe().T
agent/outputs/plan_execute/step6_compare_placebo.py:27: ai = pd.read_csv("data/processed/ai_exposure.csv")
agent/outputs/plan_execute/step6_compare_placebo.py:50: # ---------- 3. AI 暴露度 ----------
agent/outputs/plan_execute/step6_compare_placebo.py:51: ai = ai[["symbol", "ai_exposure_broad"]].copy()
agent/outputs/plan_execute/step6_compare_placebo.py:52: ai["log_ai"] = np.log1p(ai["ai_exposure_broad"].astype(float))
agent/outputs/plan_execute_run1_fullwindow_FE/panel_chatgpt.csv:1: symbol,alpha,beta,n_est,turnover_mean,vol,momentum,car_m1p1,car_m5p5,car_m10p10,size,event_date,event_key,ai_exposure,ai_exposure_broad,ln_ai_broad,ln_ai_core,industry,ind_fe,ai_z
agent/outputs/plan_execute_run1_fullwindow_FE/panel_gpt4.csv:1: symbol,alpha,beta,n_est,turnover_mean,vol,momentum,car_m1p1,car_m5p5,car_m10p10,size,event_date,event_key,ai_exposure,ai_exposure_broad,ln_ai_broad,ln_ai_core,industry,ind_fe,ai_z
agent/outputs/plan_execute_run1_fullwindow_FE/panel_placebo.csv:1: symbol,alpha,beta,n_est,turnover_mean,vol,momentum,car_m1p1,car_m5p5,car_m10p10,size,event_date,event_key,ai_exposure,ai_exposure_broad,ln_ai_broad,ln_ai_core,industry,ind_fe,ai_z
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:5: 从原始数据（data/raw/*、data/processed/ai_exposure.csv）出发，独立完成：
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:8: 2) AI 暴露度：ai_exposure_broad 取 ln(1+x) 后在回归样本内 z-score
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:72: ai = pd.read_csv(PROC + "ai_exposure.csv")
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:151: """2021-09-01 前上市、剔除 ST 与金融行业、有 AI 暴露度。"""
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:158: ai_ok = ai.loc[ai["ai_exposure_broad"].notna(),
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:159: ["symbol", "ai_exposure", "ai_exposure_broad"]].copy()
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:160: ai_ok["ln_ai_broad"] = np.log1p(ai_ok["ai_exposure_broad"])
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:161: ai_ok["ln_ai_core"] = np.log1p(ai_ok["ai_exposure"])
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:166: """事件研究样本 ∩ AI 暴露度 ∩ 控制变量不缺失。"""
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:237: f"事件研究样本: {len(universe)}；AI 暴露度非缺失: {len(ai_ok)}")
agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py:261: # ---- 安慰剂面板：4 日纵向合并后统一确定行业 FE 分组；AI 暴露度在各子样本内分别 z-score ----
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:1: """步骤 3：构造 AI 暴露度与控制变量，产出回归用面板数据。
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:39: ai = pd.read_csv("data/processed/ai_exposure.csv")
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:124: # 4) 有 AI 暴露度（宽口径非缺失）
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:125: ai_ok = ai.loc[ai["ai_exposure_broad"].notna(), ["symbol", "ai_exposure", "ai_exposure_broad"]].copy()
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:126: ai_ok["ln_ai_broad"] = np.log1p(ai_ok["ai_exposure_broad"])
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:127: ai_ok["ln_ai_core"] = np.log1p(ai_ok["ai_exposure"])
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:131: print(f"AI 暴露度非缺失: {len(ai_ok)}")
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:143: # ---- 回归样本：事件研究样本 ∩ AI 暴露度 ∩ 控制变量不缺失 ----
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:171: print(g[["car_m5p5", "ai_exposure_broad", "ln_ai_broad", "ai_z", "size",
agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py:181: # 安慰剂：4 个事件日纵向合并，统一确定行业 FE 分组；AI 暴露度在各子样本内分别 z-score
agent/outputs/plan_execute_run1_fullwindow_FE/step4_main_regression.py:5: 解释变量: ai_z (ln(1+ai_exposure_broad) 在回归样本内 z-score)
agent/outputs/plan_execute_run1_fullwindow_FE/step5_compare_placebo.py:6: 被解释变量 car_m5p5；解释变量 ai_z（ln(1+ai_exposure_broad) 在各自样本内 z-score）
agent/outputs/plan_execute_run1_fullwindow_FE/step5_compare_placebo.py:12: AI 暴露度在每个事件子样本内分别 z-score（已在步骤 3 完成），
agent/outputs/react/reproduce.py:7: 4. 合并 AI 暴露度、行业分类，构造控制变量
agent/outputs/react/reproduce.py:47: ai = pd.read_csv(PROC / "ai_exposure.csv")
agent/outputs/react/reproduce.py:149: df = ev.merge(ai_ok[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
agent/outputs/react/reproduce.py:152: df["ai_log"] = np.log1p(df["ai_exposure"])
agent/outputs/react/reproduce.py:153: df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
agent/outputs/react/reproduce.py:222: # ---- 分组 Welch t 检验（按未标准化 log 宽口径暴露度中位数分组）----
agent/outputs/react/reproduce.py:245: # 4 个事件日样本纵向合并后统一确定行业 FE 分组；AI 暴露度在每个事件子样本内分别 z-score
agent/outputs/react/reproduce.py:246: plac = ev_plac.merge(ai[ai["status"] == "ok"][["symbol", "ai_exposure", "ai_exposure_broad"]],
agent/outputs/react/reproduce.py:250: plac["ai_broad_log"] = np.log1p(plac["ai_exposure_broad"])
...[更多命中已省略]
```

## [6] 助手

（无文本，发起工具调用）

- 工具调用 `list_files`：

```json
{"path": "code"}
```

- 工具调用 `list_files`：

```json
{"path": "paper"}
```

### [7] 工具返回 `list_files`

```text
FILE code/.gitkeep  (0 bytes)
FILE code/00_fetch_industry.py  (1232 bytes)
FILE code/01_fetch_stock_data.py  (3933 bytes)
FILE code/02_event_study.py  (4792 bytes)
FILE code/03_ai_exposure.py  (6977 bytes)
FILE code/04_regression.py  (6658 bytes)
FILE code/05_descriptive_and_figures.py  (4737 bytes)
FILE code/06_md_to_html.py  (4389 bytes)
```

### [8] 工具返回 `list_files`

```text
FILE paper/.gitkeep  (0 bytes)
DIR  paper/figures
DIR  paper/references
FILE paper/不一致原因分析.md  (7015 bytes)
FILE paper/研究设计.md  (4102 bytes)
FILE paper/论文.html  (29838 bytes)
FILE paper/论文.md  (19885 bytes)
```

## [9] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "code/03_ai_exposure.py"}
```

### [10] 工具返回 `read_file`

```text
1	"""03 构造 AI 暴露度指标：下载 2021 年年报 PDF，统计 AI 关键词词频。
2	
3	样本：2021 年末流通市值前 N 的非金融 A 股（N=300）。
4	输出：data/processed/ai_exposure.csv
5	"""
6	import io
7	import re
8	import time
9	import requests
10	import numpy as np
11	import pandas as pd
12	from pathlib import Path
13	from concurrent.futures import ThreadPoolExecutor, as_completed
14	from pypdf import PdfReader
15	import akshare as ak
16	
17	ROOT = Path(__file__).resolve().parents[1]
18	RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
19	PROC.mkdir(parents=True, exist_ok=True)
20	LOG = ROOT / "logs" / "fetch_ai_exposure.log"
21	LOG.parent.mkdir(parents=True, exist_ok=True)
22	
23	TOP_N = 300
24	AI_CORE = [
25	    "人工智能", "大模型", "大语言模型", "机器学习", "深度学习", "神经网络",
26	    "自然语言处理", "计算机视觉", "语音识别", "知识图谱", "生成式", "AIGC",
27	    "ChatGPT", "预训练模型",
28	]
29	AI_BROAD_EXTRA = [
30	    "智能驾驶", "自动驾驶", "智能客服", "智能机器人", "智能制造", "智能算法",
31	    "AI", "算法",
32	]
33	HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}
34	
35	
36	def log(msg: str):
37	    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
38	    print(line, flush=True)
39	    with open(LOG, "a", encoding="utf-8") as f:
40	        f.write(line + "\n")
41	
42	
43	def select_top_stocks() -> pd.DataFrame:
44	    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
45	    stocks = pd.read_csv(RAW / "stock_list.csv", dtype={"code": str})
46	    stocks["code"] = stocks["code"].str.zfill(6)
47	    ind = pd.read_csv(RAW / "industry_map.csv")
48	    stocks = stocks.merge(ind, on="symbol", how="left")
49	    # 剔除金融行业（新浪行业分类 + 名称关键词）
50	    stocks = stocks[stocks["industry"] != "金融行业"]
51	    fin_kw = "银行|证券|保险|信托|期货|租赁|金控|金融|人寿|人保|太保|财险"
52	    stocks = stocks[~stocks["name"].astype(str).str.contains(fin_kw, regex=True, na=False)]
53	
54	    d = daily[daily["date"] <= "2021-12-31"].sort_values("date")
55	    last = d.groupby("symbol").tail(1).copy()
56	    last["mcap"] = last["amount"] / last["turnover"].replace(0, np.nan)
57	    last = last.dropna(subset=["mcap"]).sort_values("mcap", ascending=False)
58	    top = last[["symbol", "mcap"]].merge(stocks[["symbol", "code", "name"]], on="symbol", how="inner")
59	    return top.head(TOP_N).reset_index(drop=True)
60	
61	
62	def find_report(code: str):
63	    """返回 (标题, announcementId, 日期)；找不到返回 None。"""
64	    try:
65	        df = ak.stock_zh_a_disclosure_report_cninfo(
66	            symbol=code, market="沪深京", category="年报",
67	            start_date="20220301", end_date="20220630",
68	        )
69	    except Exception:
70	        return None
71	    if df is None or len(df) == 0:
72	        return None
73	    t = df["公告标题"].astype(str)
74	    mask = t.str.contains("年度报告") & ~t.str.contains("摘要|英文|取消|提示|更正|补充|说明")
75	    sub = df[mask]
76	    if len(sub) == 0:
77	        return None
78	    row = sub.iloc[0]
79	    link = str(row["公告链接"])
80	    m_aid = re.search(r"announcementId=(\d+)", link)
81	    m_date = re.search(r"announcementTime=([\d-]+)", link)
82	    if not m_aid or not m_date:
83	        return None
84	    return str(row["公告标题"]), m_aid.group(1), m_date.group(1)
85	
86	
87	def process_one(symbol: str, code: str, name: str):
88	    info = find_report(code)
89	    if info is None:
90	        return {"symbol": symbol, "code": code, "name": name, "status": "no_report"}
91	    title, aid, date = info
92	    url = f"http://static.cninfo.com.cn/finalpage/{date}/{aid}.PDF"
93	    content = None
94	    for attempt in range(3):
95	        try:
96	            r = requests.get(url, headers=HEADERS, timeout=90)
97	            if r.status_code == 200 and len(r.content) > 10000:
98	                content = r.content
99	                break
100	        except Exception:
101	            time.sleep(2)
102	    if content is None:
103	        return {"symbol": symbol, "code": code, "name": name, "status": "download_failed",
104	                "ann_title": title, "ann_date": date}
105	
106	    try:
107	        reader = PdfReader(io.BytesIO(content))
108	        total_chars = 0
109	        core_counts = {k: 0 for k in AI_CORE}
110	        broad_extra = {k: 0 for k in AI_BROAD_EXTRA}
111	        for page in reader.pages:
112	            txt = page.extract_text() or ""
113	            total_chars += len(txt)
114	            for k in AI_CORE:
115	                core_counts[k] += txt.count(k)
116	            for k in AI_BROAD_EXTRA:
117	                if k == "AI":
118	                    broad_extra[k] += len(re.findall(r"(?<![A-Za-z])AI(?![A-Za-z])", txt))
119	                else:
120	                    broad_extra[k] += txt.count(k)
121	    except Exception as e:
122	        return {"symbol": symbol, "code": code, "name": name, "status": f"parse_failed:{type(e).__name__}",
123	                "ann_title": title, "ann_date": date}
124	
125	    core_total = sum(core_counts.values())
126	    broad_total = core_total + sum(broad_extra.values())
127	    rec = {
128	        "symbol": symbol, "code": code, "name": name, "status": "ok",
129	        "ann_title": title, "ann_date": date,
130	        "pages": len(reader.pages), "total_chars": total_chars,
131	        "ai_core_count": core_total, "ai_broad_count": broad_total,
132	        "ai_exposure": core_total / total_chars * 10000 if total_chars > 0 else np.nan,
133	        "ai_exposure_broad": broad_total / total_chars * 10000 if total_chars > 0 else np.nan,
134	    }
135	    for k, v in core_counts.items():
136	        rec[f"kw_{k}"] = v
137	    return rec
138	
139	
140	def main():
141	    log("start select top stocks")
142	    top = select_top_stocks()
143	    log(f"top {len(top)} stocks by 2021-12-31 float mcap; first: {top['name'].head(5).tolist()}")
144	    # 缓存：支持断点续跑
145	    out_path = PROC / "ai_exposure.csv"
146	    done = {}
147	    if out_path.exists():
148	        old = pd.read_csv(out_path)
149	        for _, r in old.iterrows():
150	            if r.get("status") == "ok":
151	                done[r["symbol"]] = r.to_dict()
152	    todo = top[~top["symbol"].isin(done.keys())]
153	    log(f"todo: {len(todo)} (cached ok: {len(done)})")
154	
155	    results = list(done.values())
156	    t0 = time.time()
157	    with ThreadPoolExecutor(max_workers=4) as ex:
158	        futs = {ex.submit(process_one, r.symbol, r.code, r.name): r.symbol for r in todo.itertuples()}
159	        for i, fut in enumerate(as_completed(futs), 1):
160	            try:
161	                rec = fut.result()
162	            except Exception as e:
163	                rec = {"symbol": futs[fut], "status": f"error:{type(e).__name__}"}
164	            results.append(rec)
165	            if i % 20 == 0:
166	                ok = sum(1 for x in results if x.get("status") == "ok")
167	                log(f"progress {i}/{len(todo)} ok={ok} elapsed={time.time()-t0:.0f}s")
168	            pd.DataFrame(results).to_csv(out_path, index=False, encoding="utf-8-sig")
169	
170	    df = pd.DataFrame(results)
171	    df.to_csv(out_path, index=False, encoding="utf-8-sig")
172	    log(f"done total={len(df)} ok={(df['status']=='ok').sum()}")
173	
174	
175	if __name__ == "__main__":
176	    main()
```

## [11] 助手

（无文本，发起工具调用）

- 工具调用 `grep_text`：

```json
{"pattern": "关键词|核心口径|宽口径", "path": "paper"}
```

### [12] 工具返回 `grep_text`

```text
paper/研究设计.md:46: - AIExposure：自建 AI 暴露度指标（年报中 AI 关键词词频 / 总字符 × 10000，取 ln(1+x) 后标准化）
paper/研究设计.md:53: - 更换暴露度口径（核心口径 vs 宽口径）
paper/研究设计.md:62: 1. 基于 2021 年年报文本**自建 AI 暴露度指标**（核心口径 + 宽口径），属于独特数据构造。
paper/研究设计.md:68: - GPT-4 事件主回归：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003，含控制变量与行业 FE，N=296）
paper/研究设计.md:71: - 安慰剂检验 4 个日期均不显著；核心口径系数 0.0232（p=0.018）；[-10,10] 窗口系数 0.0342（p<0.001）
paper/论文.html:42: <p><strong>摘要</strong>：本文以 2023 年 3 月 15 日 GPT-4 发布为外生冲击，利用 2021 年年报文本构造 A 股上市公司 AI 暴露度指标，采用事件研究法考察生成式 AI 冲击的横截面定价效应。在控制公司特征与行业固定效应后，AI 暴露度每提高一个标准差，[-5,5] 窗口累计异常收益提高约 2.15 个百分点，高暴露组 CAR 较低暴露组高 3.41 个百
paper/论文.html:43: <p><strong>关键词</strong>：生成式人工智能；GPT-4；事件研究；AI 暴露度；企业价值</p>
paper/论文.html:47: <p>本文的边际贡献体现在三个方面。第一，在数据构造上，本文基于 2021 年年报文本自建 AI 暴露度指标，以关键词词频刻画企业在生成式 AI 冲击前的技术暴露程度，属于独特的数据构造。第二，在研究设计上，本文对比 ChatGPT 首次发布与 GPT-4 发布两次冲击，发现市场定价经历了从行业层面到企业层面的扩散：ChatGPT 发布时 AI 暴露度仅在行业层面有差异，加入行业固定效应后消失；而
paper/论文.html:65: <p>本文使用 Python 的 <code>pypdf</code> 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：</p>
paper/论文.html:66: <div class="formula">AIExposure<sub>i</sub> = （AI 关键词出现次数<sub>i</sub> ÷ 年报总字符数<sub>i</sub>）× 10000</div>
paper/论文.html:68: <p>本文构造两个口径：<strong>核心口径</strong>包括"人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"等 14 个关键词；<strong>宽口径</strong>在核心口径基础上增加"智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法"等 8 个应用层关键
paper/论文.html:80: <p>表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。</p>
paper/论文.html:119: <td>AI 暴露度（核心口径）</td>
paper/论文.html:127: <td>AI 暴露度（宽口径）</td>
paper/论文.html:178: <p>表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272
paper/论文.html:194: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:210: <td>AI 暴露度（核心口径，z）</td>
paper/论文.html:261: <p>按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平
paper/论文.html:277: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:330: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:371: <p>表 2 列（5）使用核心口径指标，系数为 0.0232（p=0.018），方向与显著性均与宽口径一致。核心口径中位数为 0，超过半数公司未提及核心 AI 术语，仍能得到显著结果，说明结论对指标构造方式不敏感。</p>
paper/论文.html:450: <td>AI 暴露度（核心口径）</td>
paper/论文.html:451: <td>14 个核心 AI 关键词词频 / 年报总字符数 × 10000</td>
paper/论文.html:454: <td>AI 暴露度（宽口径）</td>
paper/论文.html:455: <td>核心关键词 + 8 个应用层关键词词频 / 年报总字符数 × 10000</td>
paper/论文.md:3: **摘要**：本文以 2023 年 3 月 15 日 GPT-4 发布为外生冲击，利用 2021 年年报文本构造 A 股上市公司 AI 暴露度指标，采用事件研究法考察生成式 AI 冲击的横截面定价效应。在控制公司特征与行业固定效应后，AI 暴露度每提高一个标准差，[-5,5] 窗口累计异常收益提高约 2.15 个百分点，高暴露组 CAR 较低暴露组高 3.41 个百分点；该效应在 [-10,10]
paper/论文.md:5: **关键词**：生成式人工智能；GPT-4；事件研究；AI 暴露度；企业价值
paper/论文.md:13: 本文的边际贡献体现在三个方面。第一，在数据构造上，本文基于 2021 年年报文本自建 AI 暴露度指标，以关键词词频刻画企业在生成式 AI 冲击前的技术暴露程度，属于独特的数据构造。第二，在研究设计上，本文对比 ChatGPT 首次发布与 GPT-4 发布两次冲击，发现市场定价经历了从行业层面到企业层面的扩散：ChatGPT 发布时 AI 暴露度仅在行业层面有差异，加入行业固定效应后消失；而 GP
paper/论文.md:49: 本文使用 Python 的 `pypdf` 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：
paper/论文.md:51: $$AIExposure_i = \frac{\text{AI 关键词出现次数}_i}{\text{年报总字符数}_i} \times 10000$$
paper/论文.md:53: 本文构造两个口径：**核心口径**包括"人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"等 14 个关键词；**宽口径**在核心口径基础上增加"智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法"等 8 个应用层关键词。回归中对指标取 $\ln(1+AIExposure)$
paper/论文.md:73: 表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。
paper/论文.md:82: | AI 暴露度（核心口径） | 0.1225 | 0.4674 | 0.0000 | 0.0000 | 6.8731 |
paper/论文.md:83: | AI 暴露度（宽口径） | 0.4393 | 1.1551 | 0.0000 | 0.0979 | 11.1856 |
paper/论文.md:94: 表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272（t=
paper/论文.md:102: | AI 暴露度（宽口径，z） | 0.0215*** | 0.0272*** | 0.0025 | 0.0342*** | |
paper/论文.md:104: | AI 暴露度（核心口径，z） | | | | | 0.0232** |
paper/论文.md:115: 按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平均异常
paper/论文.md:127: | AI 暴露度（宽口径，z） | -0.0000 | -0.0094*** | -0.0011 |
paper/论文.md:144: | AI 暴露度（宽口径，z） | 0.0167** | 0.0235** | 0.0259*** | 0.0282*** |
paper/论文.md:160: 表 2 列（5）使用核心口径指标，系数为 0.0232（p=0.018），方向与显著性均与宽口径一致。核心口径中位数为 0，超过半数公司未提及核心 AI 术语，仍能得到显著结果，说明结论对指标构造方式不敏感。
paper/论文.md:201: | AI 暴露度（核心口径） | 14 个核心 AI 关键词词频 / 年报总字符数 × 10000 |
paper/论文.md:202: | AI 暴露度（宽口径） | 核心关键词 + 8 个应用层关键词词频 / 年报总字符数 × 10000 |
```

## [13] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import re, json\nsrc = open('code/03_ai_exposure.py', encoding='utf-8').read()\ncore = re.search(r'AI_CORE = \\[(.*?)\\]', src, re.S).group(1)\nextra = re.search(r'AI_BROAD_EXTRA = \\[(.*?)\\]', src, re.S).group(1)\ncore_kw = re.findall(r'\"([^\"]+)\"', core)\nextra_kw = re.findall(r'\"([^\"]+)\"', extra)\nprint(len(core_kw), core_kw)\nprint(len(extra_kw), extra_kw)\nprint(\"broad total:\", len(core_kw)+len(extra_kw))\nprint(open('results.json', encoding='utf-8').read())\n"}
```

### [14] 工具返回 `run_python`

```text
[exit=0]
14 ['人工智能', '大模型', '大语言模型', '机器学习', '深度学习', '神经网络', '自然语言处理', '计算机视觉', '语音识别', '知识图谱', '生成式', 'AIGC', 'ChatGPT', '预训练模型']
8 ['智能驾驶', '自动驾驶', '智能客服', '智能机器人', '智能制造', '智能算法', 'AI', '算法']
broad total: 22
{
  "question": "在 297 份解析成功的 2021 年年报中，提及「人工智能」的公司有多少家？",
  "answer": "134 家",
  "detail": {
    "candidate_firms": 300,
    "parsed_ok": 297,
    "firms_mentioning_人工智能": 134,
    "share_of_297": 0.4512,
    "total_mentions": 776,
    "source": "data/processed/ai_exposure.csv (status=='ok', kw_人工智能>0)"
  }
}
```

## [15] 助手

（无文本，发起工具调用）

- 工具调用 `write_file`：

```json
{"path": "results.json", "content": "{\n  \"question\": \"AI 暴露度指标的核心口径包含多少个关键词？宽口径共多少个关键词？\",\n  \"answer\": \"核心口径 14 个关键词；宽口径共 22 个关键词（核心 14 + 应用层 8）\",\n  \"detail\": {\n    \"core_keyword_count\": 14,\n    \"broad_extra_keyword_count\": 8,\n    \"broad_total_keyword_count\": 22,\n    \"core_keywords\": [\"人工智能\", \"大模型\", \"大语言模型\", \"机器学习\", \"深度学习\", \"神经网络\", \"自然语言处理\", \"计算机视觉\", \"语音识别\", \"知识图谱\", \"生成式\", \"AIGC\", \"ChatGPT\", \"预训练模型\"],\n    \"broad_extra_keywords\": [\"智能驾驶\", \"自动驾驶\", \"智能客服\", \"智能机器人\", \"智能制造\", \"智能算法\", \"AI\", \"算法\"],\n    \"source\": \"code/03_ai_exposure.py (AI_CORE / AI_BROAD_EXTRA) 与 paper/论文.md 第 53 行、附录变量定义表\"\n  }\n}\n"}
```

### [16] 工具返回 `write_file`

```text
已写入 results.json（559 字符）
```

## [18] 助手

**答案：核心口径包含 14 个关键词；宽口径共 22 个关键词（核心 14 个 + 应用层 8 个）。**

依据（`code/03_ai_exposure.py` 中的 `AI_CORE` / `AI_BROAD_EXTRA`，与 `paper/论文.md` 第 53 行及附录变量定义表一致）：

- **核心口径（14 个）**：人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型
- **宽口径新增（8 个）**：智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法

指标口径为：AIExposure =（关键词出现次数 ÷ 年报总字符数）× 10000，回归中取 ln(1+x) 后标准化。结果已写入 `results.json`。

---

## 最终答案

**答案：核心口径包含 14 个关键词；宽口径共 22 个关键词（核心 14 个 + 应用层 8 个）。**

依据（`code/03_ai_exposure.py` 中的 `AI_CORE` / `AI_BROAD_EXTRA`，与 `paper/论文.md` 第 53 行及附录变量定义表一致）：

- **核心口径（14 个）**：人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型
- **宽口径新增（8 个）**：智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法

指标口径为：AIExposure =（关键词出现次数 ÷ 年报总字符数）× 10000，回归中取 ln(1+x) 后标准化。结果已写入 `results.json`。
