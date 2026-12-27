# Harness 对话记录：react / question_Q47

- 时间：2026-12-27T14:00:30
- harness：`react`
- task：`question_Q47`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：核心口径与宽口径 AI 暴露度之间的相关系数是多少？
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

我先查看工作区，了解仓库结构。

- 工具调用 `list_files`：

```json
{"path": ".", "recursive": true}
```

### [4] 工具返回 `list_files`

```text
FILE .DS_Store  (8196 bytes)
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
DIR  .screenshots/.tmp
FILE README.md  (7537 bytes)
FILE _chk.py  (2277 bytes)
FILE _q_chatgpt_fe.py  (1713 bytes)
FILE _q_check.py  (2327 bytes)
FILE _q_core_median.py  (3785 bytes)
FILE _verify_nofe.py  (1318 bytes)
DIR  agent
FILE agent/.gitkeep  (0 bytes)
FILE agent/__init__.py  (67 bytes)
DIR  agent/baselines
FILE agent/baselines/__init__.py  (95 bytes)
FILE agent/baselines/harness_direct.py  (748 bytes)
FILE agent/baselines/harness_rag.py  (2172 bytes)
FILE agent/config.py  (1867 bytes)
FILE agent/harness_plan_execute.py  (7388 bytes)
FILE agent/harness_react.py  (5854 bytes)
FILE agent/llm.py  (5799 bytes)
DIR  agent/outputs
DIR  agent/outputs/plan_execute
FILE agent/outputs/plan_execute/car_chatgpt.csv  (441203 bytes)
FILE agent/outputs/plan_execute/car_gpt4.csv  (441436 bytes)
FILE agent/outputs/plan_execute/car_placebo_1.csv  (441148 bytes)
FILE agent/outputs/plan_execute/car_placebo_2.csv  (439717 bytes)
FILE agent/outputs/plan_execute/car_placebo_3.csv  (440961 bytes)
FILE agent/outputs/plan_execute/car_placebo_4.csv  (435641 bytes)
FILE agent/outputs/plan_execute/reg_sample_gpt4.csv  (74121 bytes)
FILE agent/outputs/plan_execute/reproduce.py  (12935 bytes)
FILE agent/outputs/plan_execute/results.json  (989 bytes)
FILE agent/outputs/plan_execute/step3_car.py  (5231 bytes)
FILE agent/outputs/plan_execute/step4_controls.py  (5304 bytes)
FILE agent/outputs/plan_execute/step5_main_reg.py  (2648 bytes)
FILE agent/outputs/plan_execute/step5_results.json  (422 bytes)
FILE agent/outputs/plan_execute/step6_compare_placebo.py  (6915 bytes)
FILE agent/outputs/plan_execute/step6_results.json  (599 bytes)
DIR  agent/outputs/plan_execute_run1_fullwindow_FE
FILE agent/outputs/plan_execute_run1_fullwindow_FE/event_study_all.csv  (4676059 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/panel_chatgpt.csv  (92018 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/panel_gpt4.csv  (91651 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/panel_placebo.csv  (362271 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/reproduce.py  (14300 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/results.json  (734 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/step3_build_panel.py  (7766 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/step4_main_regression.py  (3517 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/step4_results.json  (310 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/step5_compare_placebo.py  (3656 bytes)
FILE agent/outputs/plan_execute_run1_fullwindow_FE/step5_results.json  (426 bytes)
DIR  agent/outputs/react
FILE agent/outputs/react/reproduce.py  (10956 bytes)
FILE agent/outputs/react/results.json  (988 bytes)
DIR  agent/outputs/react_run1_per_event_FE
FILE agent/outputs/react_run1_per_event_FE/reproduce.py  (9704 bytes)
FILE agent/outputs/react_run1_per_event_FE/results.json  (986 bytes)
DIR  agent/outputs/react_run2_matched_task_v2
FILE agent/outputs/react_run2_matched_task_v2/reproduce.py  (11715 bytes)
FILE agent/outputs/react_run2_matched_task_v2/results.json  (988 bytes)
FILE agent/outputs/verification_report.md  (170 bytes)
DIR  agent/questions
FILE agent/questions/build_questions.py  (17020 bytes)
FILE agent/questions/questions_50.json  (22987 bytes)
DIR  agent/questions/results
FILE agent/questions/results/direct.json  (42797 bytes)
FILE agent/questions/results/direct_scored.json  (49476 bytes)
FILE agent/questions/results/rag.json  (26390 bytes)
FILE agent/questions/results/rag_scored.json  (33343 bytes)
FILE agent/questions/results/react.json  (67523 bytes)
FILE agent/questions/results/score_summary.md  (350 bytes)
FILE agent/questions/run_questions.py  (4637 bytes)
FILE agent/questions/score_answers.py  (4345 bytes)
FILE agent/questions/题集_50题.md  (20420 bytes)
FILE agent/run_task.py  (2871 bytes)
FILE agent/selftest.py  (2816 bytes)
DIR  agent/tasks
FILE agent/tasks/reproduce_empirical.md  (4201 bytes)
FILE agent/tools.py  (10474 bytes)
FILE agent/transcript.py  (4753 bytes)
FILE agent/verify_results.py  (4630 bytes)
DIR  code
FILE code/.gitkeep  (0 bytes)
FILE code/00_fetch_industry.py  (1232 bytes)
FILE code/01_fetch_stock_data.py  (3933 bytes)
FILE code/02_event_study.py  (4792 bytes)
FILE code/03_ai_exposure.py  (6977 bytes)
FILE code/04_regression.py  (6658 bytes)
FILE code/05_descriptive_and_figures.py  (4737 bytes)
FILE code/06_md_to_html.py  (4389 bytes)
DIR  data
FILE data/.gitkeep  (0 bytes)
DIR  data/processed
FILE data/processed/ai_exposure.csv  (54047 bytes)
FILE data/processed/ar_path_by_group.csv  (1026 bytes)
FILE data/processed/ar_path_by_group_chatgpt.csv  (1024 bytes)
FILE data/processed/event_study_chatgpt.csv  (1033097 bytes)
FILE data/processed/event_study_gpt4.csv  (1022681 bytes)
FILE data/processed/event_study_placebo.csv  (4285875 bytes)
FILE data/processed/regression_results.csv  (2500 bytes)
FILE data/processed/regression_summary.txt  (61086 bytes)
FILE data/processed/table_correlation.csv  (898 bytes)
FILE data/processed/table_descriptive.csv  (587 bytes)
DIR  data/raw
FILE data/raw/index_000300.csv  (23909 bytes)
FILE data/raw/industry_map.csv  (64627 bytes)
FILE data/raw/stock_daily.csv.gz  (32980964 bytes)
FILE data/raw/stock_list.csv  (156843 bytes)
DIR  logs
FILE logs/.gitkeep  (0 bytes)
DIR  logs/agent
DIR  logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/final_answer.md  (4116 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/run.log  (6436 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/transcript.jsonl  (447376 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/transcript.md  (316978 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/usage.json  (258 bytes)
DIR  logs/agent/plan_execute_reproduce_empirical_20261227_134907
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134907/final_answer.md  (3027 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134907/run.log  (6750 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134907/transcript.jsonl  (485327 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134907/transcript.md  (357421 bytes)
FILE logs/agent/plan_execute_reproduce_empirical_20261227_134907/usage.json  (258 bytes)
FILE logs/agent/plan_execute_run2_stdout.log  (3361 bytes)
FILE logs/agent/plan_execute_run_stdout.log  (4450 bytes)
DIR  logs/agent/plan_execute_selftest_mock_20261227_011326
FILE logs/agent/plan_execute_selftest_mock_20261227_011326/final_answer.md  (23 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_011326/run.log  (1214 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_011326/transcript.jsonl  (5812 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_011326/transcript.md  (3765 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_011326/usage.json  (234 bytes)
DIR  logs/agent/plan_execute_selftest_mock_20261227_133423
FILE logs/agent/plan_execute_selftest_mock_20261227_133423/final_answer.md  (23 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133423/run.log  (1214 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133423/transcript.jsonl  (5833 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133423/transcript.md  (3785 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133423/usage.json  (234 bytes)
DIR  logs/agent/plan_execute_selftest_mock_20261227_133749
FILE logs/agent/plan_execute_selftest_mock_20261227_133749/final_answer.md  (23 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133749/run.log  (1214 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133749/transcript.jsonl  (6653 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133749/transcript.md  (4596 bytes)
FILE logs/agent/plan_execute_selftest_mock_20261227_133749/usage.json  (234 bytes)
FILE logs/agent/questions_react.log  (0 bytes)
DIR  logs/agent/react_question_Q01_20261227_135258
FILE logs/agent/react_question_Q01_20261227_135258/final_answer.md  (745 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/run.log  (1050 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/transcript.jsonl  (37513 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/transcript.md  (32543 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/usage.json  (239 bytes)
DIR  logs/agent/react_question_Q02_20261227_135305
FILE logs/agent/react_question_Q02_20261227_135305/final_answer.md  (677 bytes)
FILE logs/agent/react_question_Q02_20261227_135305/run.log  (1156 bytes)
FILE logs/agent/react_question_Q02_20261227_135305/transcript.jsonl  (28754 bytes)
FILE logs/agent/react_question_Q02_20261227_135305/transcript.md  (22900 bytes)
FILE logs/agent/react_question_Q02_20261227_135305/usage.json  (241 bytes)
DIR  logs/agent/react_question_Q03_20261227_135313
FILE logs/agent/react_question_Q03_20261227_135313/final_answer.md  (318 bytes)
FILE logs/agent/react_question_Q03_20261227_135313/run.log  (926 bytes)
FILE logs/agent/react_question_Q03_20261227_135313/transcript.jsonl  (39577 bytes)
FILE logs/agent/react_question_Q03_20261227_135313/transcript.md  (33465 bytes)
FILE logs/agent/react_question_Q03_20261227_135313/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q04_20261227_135324
FILE logs/agent/react_question_Q04_20261227_135324/final_answer.md  (863 bytes)
FILE logs/agent/react_question_Q04_20261227_135324/run.log  (1197 bytes)
FILE logs/agent/react_question_Q04_20261227_135324/transcript.jsonl  (46327 bytes)
FILE logs/agent/react_question_Q04_20261227_135324/transcript.md  (39141 bytes)
FILE logs/agent/react_question_Q04_20261227_135324/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q05_20261227_135338
FILE logs/agent/react_question_Q05_20261227_135338/final_answer.md  (799 bytes)
FILE logs/agent/react_question_Q05_20261227_135338/run.log  (1049 bytes)
FILE logs/agent/react_question_Q05_20261227_135338/transcript.jsonl  (39920 bytes)
FILE logs/agent/react_question_Q05_20261227_135338/transcript.md  (32893 bytes)
FILE logs/agent/react_question_Q05_20261227_135338/usage.json  (242 bytes)
DIR  logs/agent/react_question_Q06_20261227_135346
FILE logs/agent/react_question_Q06_20261227_135346/final_answer.md  (547 bytes)
FILE logs/agent/react_question_Q06_20261227_135346/run.log  (1054 bytes)
FILE logs/agent/react_question_Q06_20261227_135346/transcript.jsonl  (57885 bytes)
FILE logs/agent/react_question_Q06_20261227_135346/transcript.md  (48095 bytes)
FILE logs/agent/react_question_Q06_20261227_135346/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q07_20261227_135357
FILE logs/agent/react_question_Q07_20261227_135357/final_answer.md  (1479 bytes)
FILE logs/agent/react_question_Q07_20261227_135357/run.log  (1128 bytes)
FILE logs/agent/react_question_Q07_20261227_135357/transcript.jsonl  (65409 bytes)
FILE logs/agent/react_question_Q07_20261227_135357/transcript.md  (58203 bytes)
FILE logs/agent/react_question_Q07_20261227_135357/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q08_20261227_135404
FILE logs/agent/react_question_Q08_20261227_135404/final_answer.md  (875 bytes)
FILE logs/agent/react_question_Q08_20261227_135404/run.log  (1054 bytes)
FILE logs/agent/react_question_Q08_20261227_135404/transcript.jsonl  (54648 bytes)
FILE logs/agent/react_question_Q08_20261227_135404/transcript.md  (47458 bytes)
FILE logs/agent/react_question_Q08_20261227_135404/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q09_20261227_135421
FILE logs/agent/react_question_Q09_20261227_135421/final_answer.md  (1485 bytes)
FILE logs/agent/react_question_Q09_20261227_135421/run.log  (1164 bytes)
FILE logs/agent/react_question_Q09_20261227_135421/transcript.jsonl  (55601 bytes)
FILE logs/agent/react_question_Q09_20261227_135421/transcript.md  (48913 bytes)
FILE logs/agent/react_question_Q09_20261227_135421/usage.json  (243 bytes)
DIR  logs/agent/react_question_Q10_20261227_135428
FILE logs/agent/react_question_Q10_20261227_135428/final_answer.md  (1774 bytes)
...（更多文件已省略）
```

## [5] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "data/processed/table_correlation.csv"}
```

- 工具调用 `read_file`：

```json
{"path": "code/03_ai_exposure.py"}
```

### [6] 工具返回 `read_file`

```text
1	﻿,"CAR[-1,1]","CAR[-5,5]","CAR[-10,10]",AI暴露度-核心(每万字),AI暴露度-宽口径(每万字),规模,换手率,波动率,动量,Beta
2	"CAR[-1,1]",1.0,0.524,0.428,0.071,0.047,-0.015,-0.158,-0.25,-0.188,-0.101
3	"CAR[-5,5]",0.524,1.0,0.844,0.292,0.34,-0.04,-0.098,-0.23,-0.277,-0.052
4	"CAR[-10,10]",0.428,0.844,1.0,0.394,0.401,0.052,-0.142,-0.284,-0.224,-0.09
5	AI暴露度-核心(每万字),0.071,0.292,0.394,1.0,0.813,0.014,-0.012,-0.01,-0.033,0.044
6	AI暴露度-宽口径(每万字),0.047,0.34,0.401,0.813,1.0,-0.005,0.008,0.017,-0.088,0.081
7	规模,-0.015,-0.04,0.052,0.014,-0.005,1.0,-0.35,-0.254,0.212,-0.091
8	换手率,-0.158,-0.098,-0.142,-0.012,0.008,-0.35,1.0,0.617,-0.127,0.505
9	波动率,-0.25,-0.23,-0.284,-0.01,0.017,-0.254,0.617,1.0,0.064,0.696
10	动量,-0.188,-0.277,-0.224,-0.033,-0.088,0.212,-0.127,0.064,1.0,-0.098
11	Beta,-0.101,-0.052,-0.09,0.044,0.081,-0.091,0.505,0.696,-0.098,1.0
```

### [7] 工具返回 `read_file`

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

## [8] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "code/05_descriptive_and_figures.py"}
```

- 工具调用 `grep_text`：

```json
{"pattern": "0\\.813|相关系数|corr", "path": ".", "glob": "*.md"}
```

### [9] 工具返回 `read_file`

```text
1	"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。
2	
3	输出：
4	  data/processed/table_descriptive.csv
5	  data/processed/table_correlation.csv
6	  data/processed/ar_path_by_group.csv
7	  paper/figures/fig_ar_path_gpt4.png
8	  paper/figures/fig_ar_path_chatgpt.png
9	"""
10	import numpy as np
11	import pandas as pd
12	import matplotlib
13	matplotlib.use("Agg")
14	import matplotlib.pyplot as plt
15	from pathlib import Path
16	
17	ROOT = Path(__file__).resolve().parents[1]
18	RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
19	FIG = ROOT / "paper" / "figures"
20	FIG.mkdir(parents=True, exist_ok=True)
21	
22	plt.rcParams["font.sans-serif"] = ["Songti SC", "Heiti TC", "PingFang SC", "Arial Unicode MS"]
23	plt.rcParams["axes.unicode_minus"] = False
24	
25	
26	def ar_path(daily, idx, df, event_date, title, out_png):
27	    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
28	    event_pos = int(np.where(cal["date"] >= pd.Timestamp(event_date))[0][0])
29	    win_dates = [cal["date"].iloc[event_pos + off] for off in range(-10, 11)]
30	    rel = {d: off for off, d in zip(range(-10, 11), win_dates)}
31	    rm_map = dict(zip(cal["date"], cal["rm"]))
32	
33	    d = daily[daily["symbol"].isin(df["symbol"])].copy()
34	    d = d.sort_values(["symbol", "date"])
35	    d["ret"] = d.groupby("symbol")["close"].pct_change()
36	    d = d[d["date"].isin(win_dates)].copy()
37	    d["rm"] = d["date"].map(rm_map)
38	    d = d.merge(df[["symbol", "alpha", "beta", "ai_broad_log"]], on="symbol", how="left")
39	    d["ar"] = d["ret"] - (d["alpha"] + d["beta"] * d["rm"])
40	    d["rel"] = d["date"].map(rel)
41	    med = df["ai_broad_log"].median()
42	    d["group"] = np.where(d["ai_broad_log"] > med, "高 AI 暴露组", "低 AI 暴露组")
43	
44	    path = d.groupby(["rel", "group"])["ar"].mean().unstack().reindex(range(-10, 11))
45	    fig, ax = plt.subplots(figsize=(8, 4.5))
46	    for g in ["高 AI 暴露组", "低 AI 暴露组"]:
47	        if g in path.columns:
48	            ax.plot(path.index, path[g] * 100, marker="o", markersize=3, label=g)
49	    ax.axhline(0, color="black", linewidth=0.8)
50	    ax.axvline(0, color="red", linestyle="--", linewidth=0.8, alpha=0.7)
51	    ax.set_xlabel("相对事件日（天）")
52	    ax.set_ylabel("平均异常收益 AR（%）")
53	    ax.set_title(title)
54	    ax.legend()
55	    ax.grid(alpha=0.3)
56	    fig.tight_layout()
57	    fig.savefig(out_png, dpi=200)
58	    plt.close(fig)
59	    return path
60	
61	
62	def main():
63	    ai = pd.read_csv(PROC / "ai_exposure.csv")
64	    ai = ai[ai["status"] == "ok"].copy()
65	    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
66	    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
67	    idx["rm"] = idx["close"].pct_change()
68	
69	    g4 = pd.read_csv(PROC / "event_study_gpt4.csv").merge(
70	        ai[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]], on="symbol")
71	    g4["ai_broad_log"] = np.log1p(g4["ai_exposure_broad"])
72	
73	    cols = {
74	        "car_m1p1": "CAR[-1,1]", "car_m5p5": "CAR[-5,5]", "car_m10p10": "CAR[-10,10]",
75	        "ai_exposure": "AI暴露度-核心(每万字)", "ai_exposure_broad": "AI暴露度-宽口径(每万字)",
76	        "size": "规模", "turnover": "换手率", "vol": "波动率", "momentum": "动量", "beta": "Beta",
77	    }
78	    sub = g4[list(cols)].dropna()
79	    desc = sub.describe().T
80	    desc.index = [cols[i] for i in desc.index]
81	    desc = desc[["count", "mean", "std", "min", "50%", "max"]].round(4)
82	    desc.to_csv(PROC / "table_descriptive.csv", encoding="utf-8-sig")
83	    print("=== 描述性统计（GPT-4 事件样本）===")
84	    print(desc.to_string())
85	
86	    corr = sub.corr().round(3)
87	    corr.index = [cols[i] for i in corr.index]
88	    corr.columns = [cols[i] for i in corr.columns]
89	    corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
90	    print("\n=== 相关系数 ===")
91	    print(corr.iloc[:, :4].to_string())
92	
93	    path_g4 = ar_path(daily, idx, g4, "2023-03-15",
94	                      "GPT-4 发布前后平均异常收益：高/低 AI 暴露组",
95	                      FIG / "fig_ar_path_gpt4.png")
96	    path_g4.to_csv(PROC / "ar_path_by_group.csv", encoding="utf-8-sig")
97	    print("\nGPT-4 AR path:\n", (path_g4 * 100).round(2).to_string())
98	
99	    cg = pd.read_csv(PROC / "event_study_chatgpt.csv").merge(
100	        ai[["symbol", "ai_exposure_broad"]], on="symbol")
101	    cg["ai_broad_log"] = np.log1p(cg["ai_exposure_broad"])
102	    path_cg = ar_path(daily, idx, cg, "2022-11-30",
103	                      "ChatGPT 发布前后平均异常收益：高/低 AI 暴露组",
104	                      FIG / "fig_ar_path_chatgpt.png")
105	    path_cg.to_csv(PROC / "ar_path_by_group_chatgpt.csv", encoding="utf-8-sig")
106	    print("\nChatGPT AR path:\n", (path_cg * 100).round(2).to_string())
107	
108	
109	if __name__ == "__main__":
110	    main()
```

### [10] 工具返回 `grep_text`

```text
README.md:80: - **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
agent/questions/题集_50题.md:291: ### Q46　CAR[-5,5] 与宽口径 AI 暴露度、核心口径 AI 暴露度的相关系数分别是多少？
agent/questions/题集_50题.md:297: ### Q47　核心口径与宽口径 AI 暴露度之间的相关系数是多少？
agent/questions/题集_50题.md:300: - **A 标准答案**：0.813
logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/transcript.md:263: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/transcript.md:1506: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/plan_execute_reproduce_empirical_20261227_134153_run1_fullwindow_FE/transcript.md:4048: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/plan_execute_reproduce_empirical_20261227_134907/transcript.md:289: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/plan_execute_reproduce_empirical_20261227_134907/transcript.md:4851: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q01_20261227_135258/transcript.md:163: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q02_20261227_135305/transcript.md:420: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q03_20261227_135313/transcript.md:173: 27	    corr = pd.read_csv(PROC / "table_correlation.csv", index_col=0)
logs/agent/react_question_Q04_20261227_135324/transcript.md:161: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q06_20261227_135346/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q06_20261227_135346/transcript.md:346: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q06_20261227_135346/transcript.md:403: 1	"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。
logs/agent/react_question_Q06_20261227_135346/transcript.md:407: 5	  data/processed/table_correlation.csv
logs/agent/react_question_Q06_20261227_135346/transcript.md:488: 86	    corr = sub.corr().round(3)
logs/agent/react_question_Q06_20261227_135346/transcript.md:489: 87	    corr.index = [cols[i] for i in corr.index]
logs/agent/react_question_Q06_20261227_135346/transcript.md:490: 88	    corr.columns = [cols[i] for i in corr.columns]
logs/agent/react_question_Q06_20261227_135346/transcript.md:491: 89	    corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
logs/agent/react_question_Q06_20261227_135346/transcript.md:492: 90	    print("\n=== 相关系数 ===")
logs/agent/react_question_Q06_20261227_135346/transcript.md:493: 91	    print(corr.iloc[:, :4].to_string())
logs/agent/react_question_Q07_20261227_135357/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q07_20261227_135357/transcript.md:363: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q07_20261227_135357/transcript.md:740: 1	"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。
logs/agent/react_question_Q07_20261227_135357/transcript.md:744: 5	  data/processed/table_correlation.csv
logs/agent/react_question_Q07_20261227_135357/transcript.md:825: 86	    corr = sub.corr().round(3)
logs/agent/react_question_Q07_20261227_135357/transcript.md:826: 87	    corr.index = [cols[i] for i in corr.index]
logs/agent/react_question_Q07_20261227_135357/transcript.md:827: 88	    corr.columns = [cols[i] for i in corr.columns]
logs/agent/react_question_Q07_20261227_135357/transcript.md:828: 89	    corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
logs/agent/react_question_Q07_20261227_135357/transcript.md:829: 90	    print("\n=== 相关系数 ===")
logs/agent/react_question_Q07_20261227_135357/transcript.md:830: 91	    print(corr.iloc[:, :4].to_string())
logs/agent/react_question_Q08_20261227_135404/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q08_20261227_135404/transcript.md:346: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q09_20261227_135421/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q09_20261227_135421/transcript.md:363: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q10_20261227_135428/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q11_20261227_135437/transcript.md:157: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q11_20261227_135437/transcript.md:345: ['regression_results.csv', 'ai_exposure.csv', 'event_study_placebo.csv', 'table_correlation.csv', 'ar_path_by_group_chatgpt.csv', 'regression_summary.txt', 'ar_path_by_group.csv', 'table_descriptive.c
logs/agent/react_question_Q12_20261227_135448/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q12_20261227_135448/transcript.md:478: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q13_20261227_135502/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q13_20261227_135502/transcript.md:346: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q13_20261227_135502/transcript.md:392: agent/questions/题集_50题.md:291: ### Q46　CAR[-5,5] 与宽口径 AI 暴露度、核心口径 AI 暴露度的相关系数分别是多少？
logs/agent/react_question_Q14_20261227_135508/transcript.md:69: README.md:80: - **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q15_20261227_135516/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q16_20261227_135523/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q16_20261227_135523/transcript.md:346: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q17_20261227_135532/transcript.md:140: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q17_20261227_135532/transcript.md:346: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q18_20261227_135539/transcript.md:157: 80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
logs/agent/react_question_Q18_20261227_135539/transcript.md:241: FILE data/processed/table_correlation.csv  (898 bytes)
logs/agent/react_question_Q18_20261227_135539/transcript.md:453: 1	"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。
logs/agent/react_question_Q18_20261227_135539/transcript.md:457: 5	  data/processed/table_correlation.csv
logs/agent/react_question_Q18_20261227_135539/transcript.md:538: 86	    corr = sub.corr().round(3)
logs/agent/react_question_Q18_20261227_135539/transcript.md:539: 87	    corr.index = [cols[i] for i in corr.index]
logs/agent/react_question_Q18_20261227_135539/transcript.md:540: 88	    corr.columns = [cols[i] for i in corr.columns]
logs/agent/react_question_Q18_20261227_135539/transcript.md:541: 89	    corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
logs/agent/react_question_Q18_20261227_135539/transcript.md:542: 90	    print("\n=== 相关系数 ===")
...[更多命中已省略]
```

## [11] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport pandas as pd, numpy as np\nai = pd.read_csv('data/processed/ai_exposure.csv')\nai = ai[ai['status']=='ok']\ng4 = pd.read_csv('data/processed/event_study_gpt4.csv').merge(\n    ai[['symbol','ai_exposure','ai_exposure_broad']], on='symbol')\nsub = g4[['ai_exposure','ai_exposure_broad']].dropna()\nprint('n =', len(sub))\nprint('pearson =', round(sub['ai_exposure'].corr(sub['ai_exposure_broad']), 4))\nprint('spearman =', round(sub['ai_exposure'].corr(sub['ai_exposure_broad'], method='spearman'), 4))\n# also full ai_exposure sample\nprint('full sample n =', len(ai), 'pearson =', round(ai['ai_exposure'].corr(ai['ai_exposure_broad']),4))\n"}
```

### [12] 工具返回 `run_python`

```text
[exit=0]
n = 296
pearson = 0.8134
spearman = 0.7825
full sample n = 297 pearson = 0.8134
```

## [13] 助手

（无文本，发起工具调用）

- 工具调用 `write_file`：

```json
{"path": "results.json", "content": "{\n  \"question\": \"核心口径与宽口径 AI 暴露度之间的相关系数是多少？\",\n  \"answer\": \"0.813\",\n  \"details\": {\n    \"pearson_corr_core_vs_broad\": 0.813,\n    \"pearson_corr_unrounded\": 0.8134,\n    \"spearman_corr\": 0.7825,\n    \"sample\": \"GPT-4 事件研究样本（2021 年报 AI 词频，每万字），N = 296\",\n    \"source\": \"data/processed/table_correlation.csv（由 code/05_descriptive_and_figures.py 生成，corr 保留 3 位小数）\",\n    \"note\": \"核心口径=AI_CORE 关键词词频/总字数*10000；宽口径=核心+AI_BROAD_EXTRA 关键词词频/总字数*10000\"\n  }\n}\n"}
```

### [14] 工具返回 `write_file`

```text
已写入 results.json（443 字符）
```

## [15] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "results.json"}
```

### [16] 工具返回 `read_file`

```text
1	{
2	  "question": "核心口径与宽口径 AI 暴露度之间的相关系数是多少？",
3	  "answer": "0.813",
4	  "details": {
5	    "pearson_corr_core_vs_broad": 0.813,
6	    "pearson_corr_unrounded": 0.8134,
7	    "spearman_corr": 0.7825,
8	    "sample": "GPT-4 事件研究样本（2021 年报 AI 词频，每万字），N = 296",
9	    "source": "data/processed/table_correlation.csv（由 code/05_descriptive_and_figures.py 生成，corr 保留 3 位小数）",
10	    "note": "核心口径=AI_CORE 关键词词频/总字数*10000；宽口径=核心+AI_BROAD_EXTRA 关键词词频/总字数*10000"
11	  }
12	}
```

## [18] 助手

**答案：0.813**

核心口径与宽口径 AI 暴露度之间的 Pearson 相关系数为 **0.813**（未四舍五入为 0.8134，Spearman 为 0.7825）。

- 样本：GPT-4 事件研究样本，N = 296（2021 年年报 AI 关键词词频，每万字）
- 口径：核心口径 = AI_CORE 关键词词频/总字数×10000；宽口径 = 核心 + AI_BROAD_EXTRA 关键词词频/总字数×10000
- 来源：`data/processed/table_correlation.csv`（由 `code/05_descriptive_and_figures.py` 生成，相关系数保留 3 位小数），已用 `data/processed/ai_exposure.csv` 与 `event_study_gpt4.csv` 独立复算验证

结果已写入 `results.json` 并读取确认。

---

## 最终答案

**答案：0.813**

核心口径与宽口径 AI 暴露度之间的 Pearson 相关系数为 **0.813**（未四舍五入为 0.8134，Spearman 为 0.7825）。

- 样本：GPT-4 事件研究样本，N = 296（2021 年年报 AI 关键词词频，每万字）
- 口径：核心口径 = AI_CORE 关键词词频/总字数×10000；宽口径 = 核心 + AI_BROAD_EXTRA 关键词词频/总字数×10000
- 来源：`data/processed/table_correlation.csv`（由 `code/05_descriptive_and_figures.py` 生成，相关系数保留 3 位小数），已用 `data/processed/ai_exposure.csv` 与 `event_study_gpt4.csv` 独立复算验证

结果已写入 `results.json` 并读取确认。
