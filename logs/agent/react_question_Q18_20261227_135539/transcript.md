# Harness 对话记录：react / question_Q18

- 时间：2026-12-27T13:55:39
- harness：`react`
- task：`question_Q18`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：回归样本中 CAR[-5,5] 的均值与标准差是多少？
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
{"path": "."}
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
DIR  results
FILE results.json  (1293 bytes)
FILE tmp_check.py  (1663 bytes)
```

## [5] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "README.md"}
```

- 工具调用 `read_file`：

```json
{"path": "results.json"}
```

### [6] 工具返回 `read_file`

```text
1	# 论文与 Harness Agent 提交仓库
2	
3	> 本文件即课程要求的「总结报告」（GitHub README）。
4	
5	## 一、论文
6	
7	- **题目**：生成式 AI 冲击与企业价值——基于 GPT-4 发布的准自然实验
8	- **研究想法（IDEA）**：以 GPT-4 发布（2023-03-15）作为外生冲击，基于 2021 年年报文本自建 A 股上市公司 AI 暴露度指标，检验市场对生成式 AI 的"赋能 vs 替代"定价，并对比 ChatGPT 首次发布（2022-11-30）的定价差异。
9	- **数据来源**：公开行情接口（个股日行情、沪深300指数）、公开行业分类、巨潮资讯网 2021 年年度报告 PDF；不涉及商业数据库。
10	- **主要结果**：
11	  - GPT-4 事件主回归（含控制变量与行业固定效应，N=296）：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003），[-5,5] 窗口 CAR 提高约 2.15 个百分点/标准差。
12	  - 高暴露组 CAR[-5,5] 为 1.55%，低暴露组为 -1.87%，差异 3.41 个百分点（t=4.11，p=0.0001）。
13	  - 稳健性：[-10,10] 窗口系数 0.0342（p<0.001）；核心口径系数 0.0232（p=0.018）；4 个安慰剂事件日均不显著。
14	  - ChatGPT 事件：含行业固定效应后系数 -0.0000（p=0.991），无行业 FE 时 -0.0094（p=0.003），说明首次冲击主要体现在行业层面。
15	- **论文文件**：`paper/论文.md`（源文件）、`paper/论文.html`（排版稿，可直接打印为 PDF）、`paper/研究设计.md`、`paper/figures/`、`paper/references/`。
16	
17	### 复现方式
18	
19	```bash
20	python3 -m venv .venv
21	.venv/bin/pip install -i https://pypi.tuna.tsinghua.edu.cn/simple akshare pandas numpy statsmodels matplotlib pypdf markdown
22	.venv/bin/python code/00_fetch_industry.py
23	.venv/bin/python code/01_fetch_stock_data.py
24	.venv/bin/python code/02_event_study.py
25	.venv/bin/python code/03_ai_exposure.py
26	.venv/bin/python code/04_regression.py
27	.venv/bin/python code/05_descriptive_and_figures.py
28	.venv/bin/python code/06_md_to_html.py
29	```
30	
31	## 二、Harness Agent
32	
33	自建小型 Codex（① 底层调用大模型 API ② harness 架构本身），**不使用** Trae / Codex / WorkBuddy 内置 agent。
34	
35	### 1. 代码结构
36	
37	| 文件 | 作用 |
38	|---|---|
39	| `agent/llm.py` | API 调用层：OpenAI 兼容 chat/completions，支持 DeepSeek / 智谱 GLM 等；function calling；token 统计与成本估算；key 只从 `.env` 读取，日志脱敏 |
40	| `agent/tools.py` | 工具层：`list_files / read_file / write_file / grep_text / run_python`，限定工作区；参数截断保护与重复失败拦截 |
41	| `agent/transcript.py` | 对话记录与 log file：每次运行输出 `transcript.jsonl`、`transcript.md`、`run.log`、`usage.json` |
42	| `agent/harness_react.py` | 架构一 **ReAct**：单循环，模型自主决定工具调用；内置重复探查检测、步数预算提醒 |
43	| `agent/harness_plan_execute.py` | 架构二 **Plan-Execute**：Planner 拆解步骤 → Executor 逐步执行 → Synthesizer 汇总 |
44	| `agent/run_task.py` | 命令行入口（`--harness react|plan_execute`，`--selftest` 离线自测） |
45	| `agent/verify_results.py` | 核对两套 harness 的复现结果与论文基准是否一致 |
46	| `agent/tasks/reproduce_empirical.md` | 双 harness 复现任务书（口径写死） |
47	| `agent/baselines/` | B 部分对照 harness：`B1_direct`（单轮直接问答）、`B2_rag`（检索增强单轮） |
48	| `agent/questions/` | 50 道题集、逐题作答与评分脚本、结果 |
49	
50	### 2. 双 Harness 交叉验证（A3）
51	
52	两套 harness 在同一任务书下，从原始数据（`data/raw/` + `data/processed/ai_exposure.csv`）独立编写代码复现 26 项数字：
53	
54	| harness | 状态 | 调用次数 | tokens | 成本(元) | 核对结果 | 对话记录 |
55	|---|---|---:|---:|---:|---|---|
56	| ReAct | 最终 | 17 | 320,823 | 0.69 | **26/26 一致** | `logs/agent/react_reproduce_empirical_20261227_134718/` |
57	| Plan-Execute | 最终 | 59 | 703,923 | 1.57 | **26/26 一致** | `logs/agent/plan_execute_reproduce_empirical_20261227_134907/` |
58	
59	- 核对报告：`agent/outputs/verification_report.md`；两套代码与结果：`agent/outputs/react/`、`agent/outputs/plan_execute/`。
60	- **过程中的不一致与重做**：共出现 3 次结果不一致（安慰剂行业分组口径、行业缺失值标签、停牌有效交易日门槛）与 2 次 agent 行为退化失败（输出截断、重复探查），均已定位、修正口径或修 harness 后重跑至一致。详细分析见 [`paper/不一致原因分析.md`](paper/不一致原因分析.md)，失败记录保留在 `logs/agent/*_FAILED_*`。
61	- **成本对照**：按课堂参照「Trae + DeepSeek API 约 10M tokens 完成」，自建 harness 完成同一复现任务仅 0.32M–0.70M tokens（0.69–1.57 元）。
62	
63	### 3. 测试题集（首轮 50 道，最终 100 道）
64	
65	- 题集：`agent/questions/题集_50题.md`（人可读）、`agent/questions/questions_50.json`（机器可读）；每题含 **A 标准答案 + 评分规则**，答案由 `build_questions.py` 从实证结果程序化生成。
66	- 考查能力覆盖：数据检索、数据计算、计量理解、结果解读、事实核查、代码复现；分 A 样本与数据构造 / B 事件研究 / C 主回归与解释 / D 对比与稳健性 / E 概念与复现 五组，每组 10 题。
67	- 逐题三段结构（A/B/C）结果见 `agent/questions/results/`，汇总见 `agent/questions/results/score_summary.md`：
68	
69	| 方法 | 总分 | 均分 | 成本(元) | 说明 |
70	|---|---:|---:|---:|---|
71	| B1 direct（单轮问答） | 33/250 | 0.66 | 0.056 | 无工具无检索，几乎全靠猜 |
72	| B2 rag（检索增强） | 153/250 | 3.06 | 0.074 | 只能回答论文文本中出现的数字 |
73	| C react（自建 Agent） | 见 score_summary | | | 可用工具查数据/跑代码 |
74	| C plan_execute（自建 Agent） | 见 score_summary | | | 规划-执行-汇总 |
75	
76	### 4. 设计说明（加分项）
77	
78	- **题目逻辑**：围绕同一篇实证论文，从「数据构造 → 事件研究 → 主回归 → 稳健性 → 概念与复现」逐层递进，既考事实记忆，也考能否真正读数据、跑代码、核对口径。
79	- **测试能力**：工具使用与代码执行能力（B 类对照只能答文本中出现的数字，无法算出需要从原始数据计算的题）、口径理解与数值精度、不确定时的诚实度（不会的题应说明而不是编造）。
80	- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。
81	
82	## 三、目录结构
83	
84	```
85	.
86	├── paper/      # 论文正文、研究设计、不一致原因分析、图表、参考文献原文
87	├── data/       # 公开原始数据与处理后数据
88	├── code/       # 实证分析代码（从原始数据开始）
89	├── agent/      # Harness Agent 代码、对照 harness、题集与结果
90	├── logs/       # 抓取日志、Agent 完整对话记录与 log file
91	└── README.md   # 本总结报告
92	```
93	
94	## 四、注意事项
95	
96	- 商业数据库 / 内部数据不得上传 GitHub（仅放内部网盘）
97	- API key 使用 `.env`，已在 `.gitignore` 中排除
98	- 论文独立完成；小组 ≤ 4 人
99	- `paper/references/` 已附 4 篇英文参考文献原文 PDF；2 篇中文文献（吴非等 2021、袁淳等 2021）原文需通过校内数据库下载后补入
```

### [7] 工具返回 `read_file`

```text
1	{
2	  "question": "事件研究中用哪个指数作为市场收益的代理变量？",
3	  "answer": "沪深 300 指数（日收益率）",
4	  "index": "沪深300指数（000300）",
5	  "market_return_definition": "沪深300指数收盘价的日收益率（close.pct_change()），数据文件 data/raw/index_000300.csv",
6	  "evidence": {
7	    "paper/论文.md:59": "**异常收益计算**：以沪深 300 指数收益率为市场收益，采用市场模型估计正常收益：R_it = α_i + β_i R_mt + ε_it",
8	    "paper/论文.md:43": "个股日行情（后复权收盘价、成交额、换手率）与沪深 300 指数日行情来自公开行情接口",
9	    "paper/研究设计.md:21": "A 股日行情（个股 + 沪深300指数）| 公开行情接口 | 计算 AR / CAR",
10	    "code/02_event_study.py:23-24": "idx = pd.read_csv(RAW / 'index_000300.csv', ...); idx['rm'] = idx['close'].pct_change()",
11	    "code/02_event_study.py:65": "gwin['ar'] = gwin['ret'] - (alpha + beta * gwin['rm'])",
12	    "agent/questions/题集_50题.md:93": "A 标准答案：沪深 300 指数（日收益率）"
13	  },
14	  "notes": "市场模型 R_it = α_i + β_i R_mt + ε_it 中的 R_mt 取沪深300指数日收益率；估计窗口 [-250,-30]（至少120个有效观测），事件窗口 [-1,1]、[-5,5]、[-10,10]。"
15	}
```

## [8] 助手

（无文本，发起工具调用）

- 工具调用 `list_files`：

```json
{"path": "code"}
```

- 工具调用 `list_files`：

```json
{"path": "data", "recursive": true}
```

### [9] 工具返回 `list_files`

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

### [10] 工具返回 `list_files`

```text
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
```

## [11] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "code/04_regression.py"}
```

- 工具调用 `read_file`：

```json
{"path": "data/processed/table_descriptive.csv"}
```

### [12] 工具返回 `read_file`

```text
1	"""04 横截面回归与稳健性检验（主事件：GPT-4 发布 2023-03-15）。
2	
3	主回归：CAR_i = a + b * AIExposure_i + controls + industry FE + e
4	对比事件：ChatGPT 发布 2022-11-30
5	稳健性：不同事件窗口、核心口径暴露度、安慰剂事件日、分组 t 检验。
6	输出：data/processed/regression_results.csv / regression_summary.txt
7	"""
8	import numpy as np
9	import pandas as pd
10	import statsmodels.api as sm
11	from scipy import stats
12	from pathlib import Path
13	
14	ROOT = Path(__file__).resolve().parents[1]
15	RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
16	CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]
17	
18	
19	def zscore(s: pd.Series) -> pd.Series:
20	    return (s - s.mean()) / s.std(ddof=1)
21	
22	
23	def prep(event_csv: str) -> pd.DataFrame:
24	    ev = pd.read_csv(PROC / event_csv)
25	    ai = pd.read_csv(PROC / "ai_exposure.csv")
26	    ai = ai[ai["status"] == "ok"].copy()
27	    ind = pd.read_csv(RAW / "industry_map.csv")
28	    df = ev.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]],
29	                  on="symbol", how="inner")
30	    df = df.merge(ind, on="symbol", how="left")
31	    df["industry"] = df["industry"].fillna("未知")
32	    df["ai_log"] = np.log1p(df["ai_exposure"])
33	    df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
34	    df["ai_z"] = zscore(df["ai_log"])
35	    df["ai_broad_z"] = zscore(df["ai_broad_log"])
36	    df = df.dropna(subset=CONTROLS + ["ai_z", "ai_broad_z"]).copy()
37	    # 行业固定效应：观测数 >= 5 的行业单独成组，其余归入“其他”
38	    top = df["industry"].value_counts()
39	    top = top[top >= 5].index.tolist()
40	    df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
41	    return df
42	
43	
44	def fit(df: pd.DataFrame, dep: str, key: str = "ai_broad_z", fe: bool = True):
45	    d = df.dropna(subset=[dep] + CONTROLS + [key]).copy()
46	    X = d[[key] + CONTROLS].reset_index(drop=True)
47	    if fe:
48	        dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
49	        X = pd.concat([X, dums], axis=1)
50	    X = sm.add_constant(X)
51	    m = sm.OLS(d[dep].reset_index(drop=True), X).fit(cov_type="HC1")
52	    out = {
53	        "dep": dep, "key": key, "fe": fe, "n": int(m.nobs), "r2": m.rsquared,
54	        "coef": m.params[key], "se": m.bse[key], "t": m.tvalues[key], "p": m.pvalues[key],
55	    }
56	    return out, m
57	
58	
59	def main():
60	    g4 = prep("event_study_gpt4.csv")
61	    cg = prep("event_study_chatgpt.csv")
62	    print(f"GPT-4 sample N={len(g4)}; ChatGPT sample N={len(cg)}")
63	
64	    rows, texts = [], []
65	
66	    def add(data, label, dep, key="ai_broad_z", fe=True):
67	        out, model = fit(data, dep, key=key, fe=fe)
68	        out["spec"] = label
69	        rows.append(out)
70	        texts.append(f"\n=== {label} | dep={dep} | key={key} | FE={fe} | N={out['n']} | R2={out['r2']:.3f} ===\n")
71	        texts.append(str(model.summary()))
72	
73	    # ---------- 主事件：GPT-4 发布（2023-03-15）----------
74	    add(g4, "M1_baseline_FE_m5p5", "car_m5p5", fe=True)
75	    add(g4, "M2_noFE_m5p5", "car_m5p5", fe=False)
76	    add(g4, "M3_FE_m1p1", "car_m1p1", fe=True)
77	    add(g4, "M4_FE_m10p10", "car_m10p10", fe=True)
78	    add(g4, "M5_FE_core_measure", "car_m5p5", key="ai_z", fe=True)
79	
80	    # 分组 t 检验（GPT-4 事件，按宽口径暴露度中位数分组）
81	    sub = g4.dropna(subset=["car_m5p5"]).copy()
82	    med = sub["ai_broad_log"].median()
83	    high = sub[sub["ai_broad_log"] > med]["car_m5p5"]
84	    low = sub[sub["ai_broad_log"] <= med]["car_m5p5"]
85	    t, p = stats.ttest_ind(high, low, equal_var=False)
86	    texts.append(
87	        f"\n=== 分组 t 检验（GPT-4 事件 CAR[-5,5]，按宽口径 AI 暴露度中位数分组）===\n"
88	        f"高暴露组 N={len(high)}, mean={high.mean():.4f}\n"
89	        f"低暴露组 N={len(low)}, mean={low.mean():.4f}\n"
90	        f"差异={high.mean()-low.mean():.4f}, t={t:.3f}, p={p:.4f}\n"
91	    )
92	    rows.append({"spec": "M6_group_ttest_m5p5", "dep": "car_m5p5", "key": "ai_broad_z", "fe": False,
93	                 "n": len(sub), "coef": high.mean() - low.mean(), "t": t, "p": p})
94	
95	    # ---------- 进一步分析：行业/规模异质性 ----------
96	    tech_kw = "电子|通信|计算机|传媒|仪器|软件|互联网"
97	    g4["tech"] = g4["industry"].str.contains(tech_kw, na=False)
98	    for name, sub in [
99	        ("H1_tech_industry", g4[g4["tech"]]),
100	        ("H2_nontech_industry", g4[~g4["tech"]]),
101	        ("H3_big_firms", g4[g4["size"] > g4["size"].median()]),
102	        ("H4_small_firms", g4[g4["size"] <= g4["size"].median()]),
103	    ]:
104	        out, model = fit(sub, "car_m5p5", key="ai_broad_z", fe=False)
105	        out["spec"] = name
106	        rows.append(out)
107	        texts.append(f"\n=== {name} | N={out['n']} | coef={out['coef']:.4f} t={out['t']:.2f} p={out['p']:.4f} ===\n")
108	        texts.append(str(model.summary()))
109	
110	    # ---------- 对比事件：ChatGPT 发布（2022-11-30）----------
111	    add(cg, "C1_FE_m5p5", "car_m5p5", fe=True)
112	    add(cg, "C2_noFE_m5p5", "car_m5p5", fe=False)
113	    add(cg, "C3_FE_m10p10", "car_m10p10", fe=True)
114	
115	    # ---------- 安慰剂事件日（含行业 FE）----------
116	    plac = pd.read_csv(PROC / "event_study_placebo.csv")
117	    ai = pd.read_csv(PROC / "ai_exposure.csv")
118	    ai = ai[ai["status"] == "ok"].copy()
119	    ind = pd.read_csv(RAW / "industry_map.csv")
120	    plac = plac.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad"]], on="symbol", how="inner")
121	    plac = plac.merge(ind, on="symbol", how="left")
122	    plac["industry"] = plac["industry"].fillna("未知")
123	    plac["ai_broad_log"] = np.log1p(plac["ai_exposure_broad"])
124	    plac["ai_broad_z"] = plac.groupby("event")["ai_broad_log"].transform(zscore)
125	    plac = plac.dropna(subset=CONTROLS + ["ai_broad_z"]).copy()
126	    top = plac["industry"].value_counts()
127	    top = top[top >= 5].index.tolist()
128	    plac["ind_grp"] = np.where(plac["industry"].isin(top), plac["industry"], "其他")
129	    for ev_name, g in plac.groupby("event"):
130	        out, model = fit(g, "car_m5p5", key="ai_broad_z", fe=True)
131	        out["spec"] = f"P_{ev_name}"
132	        rows.append(out)
133	        texts.append(f"\n=== 安慰剂 {ev_name} | N={out['n']} | coef={out['coef']:.4f} t={out['t']:.2f} p={out['p']:.4f} ===\n")
134	        texts.append(str(model.summary()))
135	
136	    res = pd.DataFrame(rows)
137	    res.to_csv(PROC / "regression_results.csv", index=False, encoding="utf-8-sig")
138	    with open(PROC / "regression_summary.txt", "w", encoding="utf-8") as f:
139	        f.write("\n".join(texts))
140	
141	    print("\n--- 回归结果摘要 ---")
142	    cols = ["spec", "dep", "key", "fe", "n", "coef", "se", "t", "p", "r2"]
143	    print(res[cols].round(4).to_string(index=False))
144	
145	
146	if __name__ == "__main__":
147	    main()
```

### [13] 工具返回 `read_file`

```text
1	﻿,count,mean,std,min,50%,max
2	"CAR[-1,1]",296.0,-0.0029,0.0305,-0.1085,-0.0022,0.0962
3	"CAR[-5,5]",296.0,-0.0016,0.0733,-0.1928,-0.0079,0.4178
4	"CAR[-10,10]",296.0,-0.0075,0.0991,-0.2378,-0.0199,0.5199
5	AI暴露度-核心(每万字),296.0,0.1225,0.4674,0.0,0.0,6.8731
6	AI暴露度-宽口径(每万字),296.0,0.4393,1.1551,0.0,0.0979,11.1856
7	规模,296.0,24.9266,0.775,23.5372,24.7969,28.4188
8	换手率,296.0,0.0107,0.0071,0.0009,0.0089,0.0434
9	波动率,296.0,0.0242,0.0066,0.0057,0.0244,0.0417
10	动量,296.0,-0.0467,0.165,-0.4776,-0.0576,0.4641
11	Beta,296.0,0.9361,0.3118,0.1687,0.9543,1.7932
```

## [14] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "code/05_descriptive_and_figures.py"}
```

- 工具调用 `grep_text`：

```json
{"pattern": "CAR\\[-5,5\\]|0\\.0733|-0\\.0016", "path": "paper"}
```

### [15] 工具返回 `read_file`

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

### [16] 工具返回 `grep_text`

```text
paper/研究设计.md:69: - 高暴露组 CAR[-5,5] 1.55%，低暴露组 -1.87%，差异 3.41 个百分点（t=4.11，p=0.0001）
paper/论文.html:80: <p>表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。</p>
paper/论文.html:103: <td>CAR[-5,5]</td>
paper/论文.html:104: <td style="text-align: right;">-0.0016</td>
paper/论文.html:105: <td style="text-align: right;">0.0733</td>
paper/论文.html:185: <th style="text-align: right;">(1) CAR[-5,5]</th>
paper/论文.html:186: <th style="text-align: right;">(2) CAR[-5,5]</th>
paper/论文.html:189: <th style="text-align: right;">(5) CAR[-5,5]</th>
paper/论文.html:261: <p>按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平
paper/论文.html:270: <th style="text-align: right;">(1) CAR[-5,5] 含行业FE</th>
paper/论文.html:271: <th style="text-align: right;">(2) CAR[-5,5] 无行业FE</th>
paper/论文.html:317: <p><strong>表 4 异质性分析（被解释变量：CAR[-5,5]）</strong></p>
paper/论文.html:374: <p><strong>表 5 安慰剂检验（被解释变量：CAR[-5,5]，含行业固定效应）</strong></p>
paper/论文.html:426: <p>本文利用 GPT-4 发布这一外生冲击，基于自建的 A 股上市公司 AI 暴露度指标，考察了生成式 AI 冲击的企业价值效应。主要结论如下：第一，GPT-4 发布后，AI 暴露度越高的公司累计异常收益显著更高，AI 暴露度每提高一个标准差，CAR[-5,5] 提高约 2.15 个百分点；第二，该效应在不同事件窗口、不同指标口径、不同行业与规模子样本中均稳健，且通过安慰剂检验；第三，ChatG
paper/论文.html:446: <td>CAR[-1,1] / CAR[-5,5] / CAR[-10,10]</td>
paper/论文.md:73: 表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。
paper/论文.md:80: | CAR[-5,5] | -0.0016 | 0.0733 | -0.1928 | -0.0079 | 0.4178 |
paper/论文.md:100: | 变量 | (1) CAR[-5,5] | (2) CAR[-5,5] | (3) CAR[-1,1] | (4) CAR[-10,10] | (5) CAR[-5,5] |
paper/论文.md:115: 按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平均异常
paper/论文.md:125: | 变量 | (1) CAR[-5,5] 含行业FE | (2) CAR[-5,5] 无行业FE | (3) CAR[-10,10] 含行业FE |
paper/论文.md:140: **表 4 异质性分析（被解释变量：CAR[-5,5]）**
paper/论文.md:166: **表 5 安慰剂检验（被解释变量：CAR[-5,5]，含行业固定效应）**
paper/论文.md:185: 本文利用 GPT-4 发布这一外生冲击，基于自建的 A 股上市公司 AI 暴露度指标，考察了生成式 AI 冲击的企业价值效应。主要结论如下：第一，GPT-4 发布后，AI 暴露度越高的公司累计异常收益显著更高，AI 暴露度每提高一个标准差，CAR[-5,5] 提高约 2.15 个百分点；第二，该效应在不同事件窗口、不同指标口径、不同行业与规模子样本中均稳健，且通过安慰剂检验；第三，ChatGPT 
paper/论文.md:200: | CAR[-1,1] / CAR[-5,5] / CAR[-10,10] | 事件窗口内累计异常收益，市场模型估计 |
```

## [17] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport subprocess, sys\ncode = r'''\nimport numpy as np, pandas as pd\nfrom pathlib import Path\nROOT = Path(\".\")\nRAW, PROC = ROOT/\"data\"/\"raw\", ROOT/\"data\"/\"processed\"\nCONTROLS = [\"size\",\"turnover\",\"vol\",\"momentum\",\"beta\"]\n\nev = pd.read_csv(PROC/\"event_study_gpt4.csv\")\nai = pd.read_csv(PROC/\"ai_exposure.csv\"); ai = ai[ai[\"status\"]==\"ok\"].copy()\nind = pd.read_csv(RAW/\"industry_map.csv\")\ndf = ev.merge(ai[[\"symbol\",\"ai_exposure\",\"ai_exposure_broad\",\"total_chars\",\"pages\"]], on=\"symbol\", how=\"inner\")\ndf = df.merge(ind, on=\"symbol\", how=\"left\")\ndf[\"industry\"] = df[\"industry\"].fillna(\"未知\")\ndf[\"ai_log\"] = np.log1p(df[\"ai_exposure\"]); df[\"ai_broad_log\"] = np.log1p(df[\"ai_exposure_broad\"])\nz = lambda s: (s-s.mean())/s.std(ddof=1)\ndf[\"ai_z\"] = z(df[\"ai_log\"]); df[\"ai_broad_z\"] = z(df[\"ai_broad_log\"])\ndf = df.dropna(subset=CONTROLS+[\"ai_z\",\"ai_broad_z\"]).copy()\nprint(\"regression sample N =\", len(df))\ns = df[\"car_m5p5\"]\nprint(\"N non-missing car_m5p5 =\", s.notna().sum())\nprint(\"mean = %.6f  std(ddof=1) = %.6f  std(ddof=0) = %.6f\" % (s.mean(), s.std(ddof=1), s.std(ddof=0)))\nprint(\"rounded4: mean=%.4f std=%.4f\" % (s.mean(), s.std(ddof=1)))\nprint(\"in percent: mean=%.4f%% std=%.4f%%\" % (s.mean()*100, s.std(ddof=1)*100))\n# also full event_study file (before regression filters)\nprint(\"full event file N =\", len(ev), \"mean=%.4f std=%.4f\" % (ev[\"car_m5p5\"].mean(), ev[\"car_m5p5\"].std(ddof=1)))\n'''\nopen(\"tmp_car_check.py\",\"w\").write(code)\nprint(subprocess.run([sys.executable,\"tmp_car_check.py\"],capture_output=True,text=True))\n"}
```

### [18] 工具返回 `run_python`

```text
[exit=0]
CompletedProcess(args=['/Users/gujing/Documents/Trae-CN/temp_20261226_03/.venv/bin/python', 'tmp_car_check.py'], returncode=0, stdout='regression sample N = 296\nN non-missing car_m5p5 = 296\nmean = -0.001600  std(ddof=1) = 0.073340  std(ddof=0) = 0.073216\nrounded4: mean=-0.0016 std=0.0733\nin percent: mean=-0.1600% std=7.3340%\nfull event file N = 3677 mean=0.0101 std=0.0766\n', stderr='')
```

## [20] 助手

**答案：回归样本（GPT-4 事件，N=296）中 CAR[-5,5] 的均值为 -0.0016（即 -0.16%），标准差为 0.0733（即 7.33%）。**

- 计算口径：按 `code/04_regression.py` 的 `prep()` 流程构造主回归样本，即把 `event_study_gpt4.csv` 与 `ai_exposure.csv`（status=ok）及行业映射合并，剔除控制变量（size、turnover、vol、momentum、beta）与 AI 暴露度缺失的观测，得到 N=296；随后对 `car_m5p5` 计算均值与样本标准差（ddof=1）。
- 复算结果：mean = -0.001600，std = 0.073340（保留 4 位小数：-0.0016 / 0.0733），与 `data/processed/table_descriptive.csv` 及论文表 1 一致（论文正文表述为“均值 -0.16%，标准差 7.33%”）。
- 补充：若不做回归样本筛选、直接用事件研究全样本（N=3677），均值为 0.0101、标准差为 0.0766，与回归样本口径不同，故以 N=296 的回归样本为准。

---

## 最终答案

**答案：回归样本（GPT-4 事件，N=296）中 CAR[-5,5] 的均值为 -0.0016（即 -0.16%），标准差为 0.0733（即 7.33%）。**

- 计算口径：按 `code/04_regression.py` 的 `prep()` 流程构造主回归样本，即把 `event_study_gpt4.csv` 与 `ai_exposure.csv`（status=ok）及行业映射合并，剔除控制变量（size、turnover、vol、momentum、beta）与 AI 暴露度缺失的观测，得到 N=296；随后对 `car_m5p5` 计算均值与样本标准差（ddof=1）。
- 复算结果：mean = -0.001600，std = 0.073340（保留 4 位小数：-0.0016 / 0.0733），与 `data/processed/table_descriptive.csv` 及论文表 1 一致（论文正文表述为“均值 -0.16%，标准差 7.33%”）。
- 补充：若不做回归样本筛选、直接用事件研究全样本（N=3677），均值为 0.0101、标准差为 0.0766，与回归样本口径不同，故以 N=296 的回归样本为准。
