# Harness 对话记录：react / question_Q48

- 时间：2026-12-27T14:00:44
- harness：`react`
- task：`question_Q48`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：从原始数据复现全部结果，需要按什么顺序运行 code/ 下的脚本？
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

我先查看工作区结构。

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
FILE agent/questions/results/react.json  (68590 bytes)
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
{"path": "README.md"}
```

- 工具调用 `list_files`：

```json
{"path": "code"}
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

## [8] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport re,glob\nfor f in sorted(glob.glob('code/*.py')):\n    s=open(f).read()\n    print('='*20,f)\n    # print docstring/header and any read/write paths\n    print(s[:600])\n    print('--- paths ---')\n    for m in re.findall(r\"['\\\"]([^'\\\"]*(?:data/|paper/|logs/)[^'\\\"]*)['\\\"]\", s):\n        print('  ',m)\n"}
```

### [9] 工具返回 `run_python`

```text
[exit=0]
==================== code/00_fetch_industry.py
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
--- paths ---
   00 抓取新浪行业分类，生成 symbol -> industry 映射。

输出：data/raw/industry_map.csv

==================== code/01_fetch_stock_data.py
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
 
--- paths ---
   01 抓取 A 股日行情（新浪公开接口）与沪深300指数行情。

输出:
  data/raw/stock_list.csv      股票列表（代码、名称、上市日期）
  data/raw/stock_daily.csv.gz  个股日行情（后复权）
  data/raw/index_000300.csv    沪深300指数日行情

==================== code/02_event_study.py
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
    dai
--- paths ---
   02 事件研究：市场模型估计 AR / CAR。

事件日：2022-11-30（ChatGPT 发布）；稳健性：2023-03-15（GPT-4 发布）与若干安慰剂日期。
输出：data/processed/event_study_*.csv

==================== code/03_ai_exposure.py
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
AI
--- paths ---
   03 构造 AI 暴露度指标：下载 2021 年年报 PDF，统计 AI 关键词词频。

样本：2021 年末流通市值前 N 的非金融 A 股（N=300）。
输出：data/processed/ai_exposure.csv

==================== code/04_regression.py
"""04 横截面回归与稳健性检验（主事件：GPT-4 发布 2023-03-15）。

主回归：CAR_i = a + b * AIExposure_i + controls + industry FE + e
对比事件：ChatGPT 发布 2022-11-30
稳健性：不同事件窗口、核心口径暴露度、安慰剂事件日、分组 t 检验。
输出：data/processed/regression_results.csv / regression_summary.txt
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
CONTROLS = ["size", "turnover", "vol", "momentum", "beta"]


def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddo
--- paths ---
   04 横截面回归与稳健性检验（主事件：GPT-4 发布 2023-03-15）。

主回归：CAR_i = a + b * AIExposure_i + controls + industry FE + e
对比事件：ChatGPT 发布 2022-11-30
稳健性：不同事件窗口、核心口径暴露度、安慰剂事件日、分组 t 检验。
输出：data/processed/regression_results.csv / regression_summary.txt

==================== code/05_descriptive_and_figures.py
"""05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。

输出：
  data/processed/table_descriptive.csv
  data/processed/table_correlation.csv
  data/processed/ar_path_by_group.csv
  paper/figures/fig_ar_path_gpt4.png
  paper/figures/fig_ar_path_chatgpt.png
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data" / "raw", ROOT / "data" / "processed"
FIG = ROOT / "paper" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["
--- paths ---
   05 描述性统计、相关系数矩阵与事件窗口 AR 路径图（主事件：GPT-4 发布）。

输出：
  data/processed/table_descriptive.csv
  data/processed/table_correlation.csv
  data/processed/ar_path_by_group.csv
  paper/figures/fig_ar_path_gpt4.png
  paper/figures/fig_ar_path_chatgpt.png

==================== code/06_md_to_html.py
"""06 将 paper/论文.md 转为排版美观的 paper/论文.html（可直接浏览器打开/打印为 PDF）。"""
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"

CSS = """
:root{--ink:#1a1a1a;--muted:#555;--line:#cfc8b8;--accent:#8a2f2f;}
*{box-sizing:border-box}
body{margin:0;background:#f3f0e8;color:var(--ink);
  font-family:"Songti SC","Noto Serif SC","SimSun",Georgia,serif;line-height:1.85;font-size:15.5px;}
.page{max-width:860px;margin:28px auto;background:#fffdf8;padding:56px 64px 72px;
  box-shadow:0 2px 18px rgba(0,0,0,.08);border-top:4px solid var(--accent);}
h1{f
--- paths ---
   06 将 paper/论文.md 转为排版美观的 paper/论文.html（可直接浏览器打开/打印为 PDF）。
```

## [10] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport re\nfor f in ['code/02_event_study.py','code/03_ai_exposure.py','code/04_regression.py','code/05_descriptive_and_figures.py']:\n    s=open(f).read()\n    print('='*25,f)\n    for line in s.split('\\n'):\n        if re.search(r'read_csv|to_csv|open\\(|read_text|write_text|savefig|glob|exists', line):\n            print('  ',line.strip())\n"}
```

### [11] 工具返回 `run_python`

```text
[exit=0]
========================= code/02_event_study.py
   daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
   idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
   names = pd.read_csv(RAW / "stock_list.csv")[["symbol", "code", "name"]]
   main_df.to_csv(PROC / "event_study_chatgpt.csv", index=False, encoding="utf-8-sig")
   gpt4.to_csv(PROC / "event_study_gpt4.csv", index=False, encoding="utf-8-sig")
   placebo.to_csv(PROC / "event_study_placebo.csv", index=False, encoding="utf-8-sig")
========================= code/03_ai_exposure.py
   with open(LOG, "a", encoding="utf-8") as f:
   daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
   stocks = pd.read_csv(RAW / "stock_list.csv", dtype={"code": str})
   ind = pd.read_csv(RAW / "industry_map.csv")
   if out_path.exists():
   old = pd.read_csv(out_path)
   pd.DataFrame(results).to_csv(out_path, index=False, encoding="utf-8-sig")
   df.to_csv(out_path, index=False, encoding="utf-8-sig")
========================= code/04_regression.py
   ev = pd.read_csv(PROC / event_csv)
   ai = pd.read_csv(PROC / "ai_exposure.csv")
   ind = pd.read_csv(RAW / "industry_map.csv")
   plac = pd.read_csv(PROC / "event_study_placebo.csv")
   ai = pd.read_csv(PROC / "ai_exposure.csv")
   ind = pd.read_csv(RAW / "industry_map.csv")
   res.to_csv(PROC / "regression_results.csv", index=False, encoding="utf-8-sig")
   with open(PROC / "regression_summary.txt", "w", encoding="utf-8") as f:
========================= code/05_descriptive_and_figures.py
   fig.savefig(out_png, dpi=200)
   ai = pd.read_csv(PROC / "ai_exposure.csv")
   daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
   idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
   g4 = pd.read_csv(PROC / "event_study_gpt4.csv").merge(
   desc.to_csv(PROC / "table_descriptive.csv", encoding="utf-8-sig")
   corr.to_csv(PROC / "table_correlation.csv", encoding="utf-8-sig")
   path_g4.to_csv(PROC / "ar_path_by_group.csv", encoding="utf-8-sig")
   cg = pd.read_csv(PROC / "event_study_chatgpt.csv").merge(
   path_cg.to_csv(PROC / "ar_path_by_group_chatgpt.csv", encoding="utf-8-sig")
```

## [12] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport re\ns=open('code/03_ai_exposure.py').read()\nprint(s[600:3500])\n"}
```

### [13] 工具返回 `run_python`

```text
[exit=0]
_CORE = [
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
        retu
```

## [14] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport re\ns=open('code/04_regression.py').read()\nprint(s[600:3000])\nprint('...')\ns5=open('code/05_descriptive_and_figures.py').read()\nprint(s5[600:2500])\n"}
```

### [15] 工具返回 `run_python`

```text
[exit=0]
f=1)


def prep(event_csv: str) -> pd.DataFrame:
    ev = pd.read_csv(PROC / event_csv)
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ai = ai[ai["status"] == "ok"].copy()
    ind = pd.read_csv(RAW / "industry_map.csv")
    df = ev.merge(ai[["symbol", "ai_exposure", "ai_exposure_broad", "total_chars", "pages"]],
                  on="symbol", how="inner")
    df = df.merge(ind, on="symbol", how="left")
    df["industry"] = df["industry"].fillna("未知")
    df["ai_log"] = np.log1p(df["ai_exposure"])
    df["ai_broad_log"] = np.log1p(df["ai_exposure_broad"])
    df["ai_z"] = zscore(df["ai_log"])
    df["ai_broad_z"] = zscore(df["ai_broad_log"])
    df = df.dropna(subset=CONTROLS + ["ai_z", "ai_broad_z"]).copy()
    # 行业固定效应：观测数 >= 5 的行业单独成组，其余归入“其他”
    top = df["industry"].value_counts()
    top = top[top >= 5].index.tolist()
    df["ind_grp"] = np.where(df["industry"].isin(top), df["industry"], "其他")
    return df


def fit(df: pd.DataFrame, dep: str, key: str = "ai_broad_z", fe: bool = True):
    d = df.dropna(subset=[dep] + CONTROLS + [key]).copy()
    X = d[[key] + CONTROLS].reset_index(drop=True)
    if fe:
        dums = pd.get_dummies(d["ind_grp"], prefix="ind", drop_first=True, dtype=float).reset_index(drop=True)
        X = pd.concat([X, dums], axis=1)
    X = sm.add_constant(X)
    m = sm.OLS(d[dep].reset_index(drop=True), X).fit(cov_type="HC1")
    out = {
        "dep": dep, "key": key, "fe": fe, "n": int(m.nobs), "r2": m.rsquared,
        "coef": m.params[key], "se": m.bse[key], "t": m.tvalues[key], "p": m.pvalues[key],
    }
    return out, m


def main():
    g4 = prep("event_study_gpt4.csv")
    cg = prep("event_study_chatgpt.csv")
    print(f"GPT-4 sample N={len(g4)}; ChatGPT sample N={len(cg)}")

    rows, texts = [], []

    def add(data, label, dep, key="ai_broad_z", fe=True):
        out, model = fit(data, dep, key=key, fe=fe)
        out["spec"] = label
        rows.append(out)
        texts.append(f"\n=== {label} | dep={dep} | key={key} | FE={fe} | N={out['n']} | R2={out['r2']:.3f} ===\n")
        texts.append(str(model.summary()))

    # ---------- 主事件：GPT-4 发布（2023-03-15）----------
    add(g4, "M1_baseline_FE_m5p5", "car_m5p5", fe=True)
    add(g4, "M2_noFE_m5p5", "car_m5p5", fe=False)
    add(g4, "M3_FE_m1p1", "car_m1p1", fe=True)
    add(g4, "M4_FE_m10p10", "car_m10p10", fe=True)
    add(g4, "M5_FE_core_measure", "car_m5p5", key="
...
Songti SC", "Heiti TC", "PingFang SC", "Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False


def ar_path(daily, idx, df, event_date, title, out_png):
    cal = idx.dropna(subset=["rm"]).reset_index(drop=True)
    event_pos = int(np.where(cal["date"] >= pd.Timestamp(event_date))[0][0])
    win_dates = [cal["date"].iloc[event_pos + off] for off in range(-10, 11)]
    rel = {d: off for off, d in zip(range(-10, 11), win_dates)}
    rm_map = dict(zip(cal["date"], cal["rm"]))

    d = daily[daily["symbol"].isin(df["symbol"])].copy()
    d = d.sort_values(["symbol", "date"])
    d["ret"] = d.groupby("symbol")["close"].pct_change()
    d = d[d["date"].isin(win_dates)].copy()
    d["rm"] = d["date"].map(rm_map)
    d = d.merge(df[["symbol", "alpha", "beta", "ai_broad_log"]], on="symbol", how="left")
    d["ar"] = d["ret"] - (d["alpha"] + d["beta"] * d["rm"])
    d["rel"] = d["date"].map(rel)
    med = df["ai_broad_log"].median()
    d["group"] = np.where(d["ai_broad_log"] > med, "高 AI 暴露组", "低 AI 暴露组")

    path = d.groupby(["rel", "group"])["ar"].mean().unstack().reindex(range(-10, 11))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for g in ["高 AI 暴露组", "低 AI 暴露组"]:
        if g in path.columns:
            ax.plot(path.index, path[g] * 100, marker="o", markersize=3, label=g)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="red", linestyle="--", linewidth=0.8, alpha=0.7)
    ax.set_xlabel("相对事件日（天）")
    ax.set_ylabel("平均异常收益 AR（%）")
    ax.set_title(title)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(out_png, dpi=200)
    plt.close(fig)
    return path


def main():
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ai = ai[ai["status"] == "ok"].copy()
    daily = pd.read_csv(RAW / "stock_daily.csv.gz", parse_dates=["date"])
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values
```

## [17] 助手

**答案：按编号顺序依次运行 `code/` 下的 7 个脚本（00 → 06），依赖关系如下：**

```bash
python code/00_fetch_industry.py            # 抓行业分类 → data/raw/industry_map.csv
python code/01_fetch_stock_data.py          # 抓个股日行情+沪深300 → data/raw/stock_list.csv, stock_daily.csv.gz, index_000300.csv
python code/02_event_study.py               # 市场模型 AR/CAR → data/processed/event_study_{chatgpt,gpt4,placebo}.csv
python code/03_ai_exposure.py               # 年报PDF词频 → data/processed/ai_exposure.csv
python code/04_regression.py                # 主回归+稳健性 → regression_results.csv / regression_summary.txt
python code/05_descriptive_and_figures.py   # 描述统计/相关系数/AR路径图 → table_*.csv, ar_path_by_group*.csv, paper/figures/*.png
python code/06_md_to_html.py                # paper/论文.md → paper/论文.html
```

**顺序不可调换的关键依赖（由脚本读写路径确认）：**

1. `00` 与 `01` 是纯抓取步骤，产出 `data/raw/` 下的三张基础表；`02`、`03`、`05` 都要读 `stock_daily.csv.gz`、`index_000300.csv`、`stock_list.csv`，`03`、`04` 还要读 `industry_map.csv`，所以 `00`、`01` 必须最先跑（两者之间无相互依赖，但 `03` 需要 `industry_map.csv` 剔除金融股，故 `00` 应在 `03` 之前）。
2. `02` 必须在 `04`、`05` 之前：`04` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`，`05` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`。
3. `03` 必须在 `04`、`05` 之前：两者都读 `ai_exposure.csv`（且只保留 `status=="ok"` 的样本）。
4. `04` 与 `05` 之间无依赖，可互换；但 `05` 依赖 `02`+`03`，`04` 依赖 `02`+`03`+`00`。
5. `06` 最后跑，只读 `paper/论文.md`，与前面数据脚本无依赖，但需在论文正文定稿后执行。

**一句话总结**：`00 → 01 → 02 → 03 → 04 → 05 → 06`（其中 00/01 为抓取层，02/03 为中间产物层，04/05 为结果层，06 为排版层）。

---

## 最终答案

**答案：按编号顺序依次运行 `code/` 下的 7 个脚本（00 → 06），依赖关系如下：**

```bash
python code/00_fetch_industry.py            # 抓行业分类 → data/raw/industry_map.csv
python code/01_fetch_stock_data.py          # 抓个股日行情+沪深300 → data/raw/stock_list.csv, stock_daily.csv.gz, index_000300.csv
python code/02_event_study.py               # 市场模型 AR/CAR → data/processed/event_study_{chatgpt,gpt4,placebo}.csv
python code/03_ai_exposure.py               # 年报PDF词频 → data/processed/ai_exposure.csv
python code/04_regression.py                # 主回归+稳健性 → regression_results.csv / regression_summary.txt
python code/05_descriptive_and_figures.py   # 描述统计/相关系数/AR路径图 → table_*.csv, ar_path_by_group*.csv, paper/figures/*.png
python code/06_md_to_html.py                # paper/论文.md → paper/论文.html
```

**顺序不可调换的关键依赖（由脚本读写路径确认）：**

1. `00` 与 `01` 是纯抓取步骤，产出 `data/raw/` 下的三张基础表；`02`、`03`、`05` 都要读 `stock_daily.csv.gz`、`index_000300.csv`、`stock_list.csv`，`03`、`04` 还要读 `industry_map.csv`，所以 `00`、`01` 必须最先跑（两者之间无相互依赖，但 `03` 需要 `industry_map.csv` 剔除金融股，故 `00` 应在 `03` 之前）。
2. `02` 必须在 `04`、`05` 之前：`04` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`，`05` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`。
3. `03` 必须在 `04`、`05` 之前：两者都读 `ai_exposure.csv`（且只保留 `status=="ok"` 的样本）。
4. `04` 与 `05` 之间无依赖，可互换；但 `05` 依赖 `02`+`03`，`04` 依赖 `02`+`03`+`00`。
5. `06` 最后跑，只读 `paper/论文.md`，与前面数据脚本无依赖，但需在论文正文定稿后执行。

**一句话总结**：`00 → 01 → 02 → 03 → 04 → 05 → 06`（其中 00/01 为抓取层，02/03 为中间产物层，04/05 为结果层，06 为排版层）。
