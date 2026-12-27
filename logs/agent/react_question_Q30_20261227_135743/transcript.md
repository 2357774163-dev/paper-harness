# Harness 对话记录：react / question_Q30

- 时间：2026-12-27T13:57:43
- harness：`react`
- task：`question_Q30`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：主回归结果支持哪一个假说？是「赋能」还是「替代」？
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
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
DIR  .screenshots/.tmp
FILE README.md  (7537 bytes)
FILE _chk.py  (2277 bytes)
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
FILE agent/questions/results/react.json  (40883 bytes)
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
FILE logs/agent/react_question_Q10_20261227_135428/run.log  (1128 bytes)
FILE logs/agent/react_question_Q10_20261227_135428/transcript.jsonl  (65496 bytes)
FILE logs/agent/react_question_Q10_20261227_135428/transcript.md  (59164 bytes)
FILE logs/agent/react_question_Q10_20261227_135428/usage.json  (243 bytes)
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
{"path": "."}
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
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
FILE README.md  (7537 bytes)
FILE _chk.py  (2277 bytes)
FILE _verify_nofe.py  (1318 bytes)
DIR  agent
DIR  code
DIR  data
DIR  logs
DIR  paper
DIR  results
FILE results.json  (1610 bytes)
FILE tmp_car_check.py  (1360 bytes)
FILE tmp_check.py  (1663 bytes)
```

## [8] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "results.json"}
```

- 工具调用 `list_files`：

```json
{"path": "paper"}
```

### [9] 工具返回 `read_file`

```text
1	{
2	  "question": "在 [-1,1] 短窗口下，AI 暴露度系数是多少？是否显著？",
3	  "answer": "0.0025（稳健标准误 0.0020，t=1.28，p=0.201），不显著",
4	  "coefficient": 0.0025,
5	  "std_error": 0.0020,
6	  "t_value": 1.28,
7	  "p_value": 0.201,
8	  "significant": false,
9	  "significance_level": "不显著（p=0.201 > 0.10）",
10	  "specification": "表 2 列（3）：被解释变量 CAR[-1,1]，解释变量为 AI 暴露度（宽口径，z 标准化），含控制变量与行业固定效应，N=296，R²=0.245，HC1 稳健标准误",
11	  "evidence": {
12	    "paper/论文.md:100-111": "表 2 列（3）CAR[-1,1]：AI 暴露度（宽口径，z）系数 0.0025，括号内稳健标准误 (0.0020)，无星号；N=296，R²=0.245",
13	    "paper/论文.md:156": "表 2 列（3）显示，在较短的 [-1,1] 窗口内，AI 暴露度系数为 0.0025（p=0.201），不显著；而在 [-5,5] 与 [-10,10] 窗口内系数分别增至 0.0215 与 0.0342，且均在 1% 水平上显著。",
14	    "data/processed/regression_results.csv:4": "car_m1p1,ai_broad_z,True,296,0.2452469483120132,0.002499932894974625,0.0019565062140556697,1.2777536186774887,0.20133631292749077,M3_FE_m1p1",
15	    "code/04_regression.py:76": "add(g4, \"M3_FE_m1p1\", \"car_m1p1\", fe=True)"
16	  },
17	  "notes": "复现代码 code/04_regression.py 的 M3_FE_m1p1 规格给出 coef=0.0024999、se=0.0019565、t=1.2778、p=0.2013，与论文表 2 列（3）一致（论文口径保留 4 位小数：0.0025，标准误 0.0020）。对比：CAR[-5,5] 系数 0.0215（p=0.003，1% 显著）、CAR[-10,10] 系数 0.0342（p<0.001，1% 显著）。"
18	}
```

### [10] 工具返回 `list_files`

```text
FILE paper/.gitkeep  (0 bytes)
DIR  paper/figures
DIR  paper/references
FILE paper/不一致原因分析.md  (7015 bytes)
FILE paper/研究设计.md  (4102 bytes)
FILE paper/论文.html  (29838 bytes)
FILE paper/论文.md  (19885 bytes)
```

## [11] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "paper/论文.md"}
```

### [12] 工具返回 `read_file`

```text
1	# 生成式 AI 冲击与企业价值——基于 GPT-4 发布的准自然实验
2	
3	**摘要**：本文以 2023 年 3 月 15 日 GPT-4 发布为外生冲击，利用 2021 年年报文本构造 A 股上市公司 AI 暴露度指标，采用事件研究法考察生成式 AI 冲击的横截面定价效应。在控制公司特征与行业固定效应后，AI 暴露度每提高一个标准差，[-5,5] 窗口累计异常收益提高约 2.15 个百分点，高暴露组 CAR 较低暴露组高 3.41 个百分点；该效应在 [-10,10] 窗口、核心口径及不同行业与规模子样本中均稳健，安慰剂检验不显著。ChatGPT 首次发布时企业层面 AI 暴露度无显著解释力，表明市场定价从行业层面扩散至企业层面。为理解生成式 AI 的价值效应提供了微观证据。
4	
5	**关键词**：生成式人工智能；GPT-4；事件研究；AI 暴露度；企业价值
6	
7	## 一、引言
8	
9	2022 年 11 月 30 日，OpenAI 发布 ChatGPT，生成式人工智能首次以对话式产品形态进入大众视野；2023 年 3 月 15 日，能力显著跃升的 GPT-4 发布，标志着大语言模型从"可用"走向"好用"。这两次外生技术冲击不仅改变了劳动力市场预期，也迅速传导至资本市场。一个自然的问题是：面对生成式 AI 的冲击，企业价值究竟是被"赋能"还是被"替代"？市场能否在企业层面识别不同公司的 AI 暴露程度？
10	
11	现有研究多从劳动力市场角度评估 AI 的冲击。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）估计大语言模型可能影响美国约 80% 的劳动者；Peng et al.（2023）发现 GitHub Copilot 可使开发者完成任务的速度提升约 56%。然而，从企业价值与资本市场定价角度，利用外生技术冲击检验"赋能还是替代"的微观证据仍然有限，尤其缺乏针对中国 A 股市场的经验研究。
12	
13	本文的边际贡献体现在三个方面。第一，在数据构造上，本文基于 2021 年年报文本自建 AI 暴露度指标，以关键词词频刻画企业在生成式 AI 冲击前的技术暴露程度，属于独特的数据构造。第二，在研究设计上，本文对比 ChatGPT 首次发布与 GPT-4 发布两次冲击，发现市场定价经历了从行业层面到企业层面的扩散：ChatGPT 发布时 AI 暴露度仅在行业层面有差异，加入行业固定效应后消失；而 GPT-4 发布后，同一行业内 AI 暴露度更高的公司获得显著更高的累计异常收益。第三，全部数据来自公开接口与公开年报，分析代码从原始数据开始可完整复现。
14	
15	本文余下部分安排如下：第二部分为文献综述与研究假说；第三部分为研究设计；第四部分为实证结果；第五部分为稳健性检验与进一步分析；第六部分为讨论与局限；第七部分为结论。
16	
17	## 二、文献综述与研究假说
18	
19	### （一）文献综述
20	
21	关于人工智能经济效应的研究主要沿两条线索展开。第一条线索关注 AI 对劳动力市场的影响。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度较高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）基于大语言模型能力评估认为，美国约 80% 的劳动者至少有 10% 的工作任务可能受到影响；Peng et al.（2023）通过 GitHub Copilot 实验发现，AI 辅助可使开发者完成任务的速度提升约 56%。
22	
23	第二条线索关注企业数字化与资本市场表现。吴非等（2021）基于 A 股上市公司年报文本构造数字化转型指标，发现数字化转型显著提升股票流动性；袁淳等（2021）发现数字化转型有助于降低企业分工中的交易成本，促进专业化分工。这些研究表明，年报文本词频是刻画企业技术特征的有效方式，且技术特征能够被资本市场定价。
24	
25	综上，现有文献已从劳动力市场和企业数字化转型角度积累了丰富证据，但针对生成式 AI 这一通用目的技术冲击，利用外生事件考察企业层面横截面定价差异的研究仍较缺乏。本文试图弥补这一空白。
26	
27	### （二）研究假说
28	
29	生成式 AI 对企业价值的影响存在两种竞争性解释。**赋能假说**认为，AI 暴露度高的企业能够更快地将大模型技术嵌入研发、生产、营销与管理流程，降低成本、提升效率，从而在冲击中获得更高的市场估值；**替代假说**认为，AI 暴露度高的企业其现有业务更容易被大模型替代，竞争壁垒被削弱，市场反应更负面。
30	
31	GPT-4 的发布相较 ChatGPT 是一次显著的能力跃升，使市场对生成式 AI 的商业化前景形成了更明确的判断。据此提出：
32	
33	**H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
34	
35	**H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
36	
37	**H3（异质性）**：AI 暴露度的定价效应在不同行业属性与不同规模的公司中均存在。
38	
39	## 三、研究设计
40	
41	### （一）样本与数据
42	
43	本文以 A 股上市公司为研究对象，数据来源如下：（1）个股日行情（后复权收盘价、成交额、换手率）与沪深 300 指数日行情来自公开行情接口；（2）行业分类来自公开行业分类数据；（3）年报文本来自巨潮资讯网公开披露的 2021 年年度报告 PDF。
44	
45	事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。
46	
47	### （二）AI 暴露度指标构造
48	
49	本文使用 Python 的 `pypdf` 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：
50	
51	$$AIExposure_i = \frac{\text{AI 关键词出现次数}_i}{\text{年报总字符数}_i} \times 10000$$
52	
53	本文构造两个口径：**核心口径**包括"人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"等 14 个关键词；**宽口径**在核心口径基础上增加"智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法"等 8 个应用层关键词。回归中对指标取 $\ln(1+AIExposure)$ 后进行标准化处理（z-score）。
54	
55	### （三）事件研究与模型设定
56	
57	**事件日**：主事件为 GPT-4 发布日 2023 年 3 月 15 日；对比事件为 ChatGPT 发布日 2022 年 11 月 30 日。
58	
59	**异常收益计算**：以沪深 300 指数收益率为市场收益，采用市场模型估计正常收益：
60	
61	$$R_{it} = \alpha_i + \beta_i R_{mt} + \varepsilon_{it}$$
62	
63	估计窗口为事件日前 [-250, -30] 个交易日，要求至少 120 个有效观测。异常收益 $AR_{it} = R_{it} - (\hat\alpha_i + \hat\beta_i R_{mt})$，累计异常收益 $CAR_i = \sum_{t} AR_{it}$，事件窗口分别为 [-1,1]、[-5,5] 与 [-10,10]。若个股在窗口内因停牌缺少交易日，有效交易日不少于窗口长度约三分之二（[-1,1] 至少 3 天、[-5,5] 至少 9 天、[-10,10] 至少 16 天）时按有效交易日求和，否则 CAR 记为缺失。
64	
65	**横截面回归**：
66	
67	$$CAR_i = \alpha + \beta \cdot AIExposure_i + \gamma \cdot Controls_i + \delta_j + \varepsilon_i$$
68	
69	其中 $Controls_i$ 包括：规模（事件前一日流通市值取对数，流通市值 = 成交额 / 换手率）、换手率（估计窗口均值）、波动率（估计窗口日收益标准差）、动量（估计窗口累计收益）、Beta（市场模型估计值）；$\delta_j$ 为行业固定效应（观测数不少于 5 的行业单独设虚拟变量，其余归入"其他"）。标准误采用 HC1 异方差稳健标准误。
70	
71	### （四）描述性统计
72	
73	表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。
74	
75	**表 1 描述性统计（N = 296）**
76	
77	| 变量 | 均值 | 标准差 | 最小值 | 中位数 | 最大值 |
78	|---|---:|---:|---:|---:|---:|
79	| CAR[-1,1] | -0.0029 | 0.0305 | -0.1085 | -0.0022 | 0.0962 |
80	| CAR[-5,5] | -0.0016 | 0.0733 | -0.1928 | -0.0079 | 0.4178 |
81	| CAR[-10,10] | -0.0075 | 0.0991 | -0.2378 | -0.0199 | 0.5199 |
82	| AI 暴露度（核心口径） | 0.1225 | 0.4674 | 0.0000 | 0.0000 | 6.8731 |
83	| AI 暴露度（宽口径） | 0.4393 | 1.1551 | 0.0000 | 0.0979 | 11.1856 |
84	| 规模 | 24.9266 | 0.7750 | 23.5372 | 24.7969 | 28.4188 |
85	| 换手率 | 0.0107 | 0.0071 | 0.0009 | 0.0089 | 0.0434 |
86	| 波动率 | 0.0242 | 0.0066 | 0.0057 | 0.0244 | 0.0417 |
87	| 动量 | -0.0467 | 0.1650 | -0.4776 | -0.0576 | 0.4641 |
88	| Beta | 0.9361 | 0.3118 | 0.1687 | 0.9543 | 1.7932 |
89	
90	## 四、实证结果
91	
92	### （一）主回归结果
93	
94	表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272（t=4.78，p<0.001），表明结果并非仅由行业间差异驱动。列（5）使用核心口径指标，系数为 0.0232（t=2.38，p=0.018），在 5% 水平上显著。上述结果支持 H1 的赋能假说。
95	
96	控制变量方面，波动率与动量的系数显著为负，说明高波动、前期涨幅较大的公司在事件窗口内表现更差；规模、换手率与 Beta 的系数不显著。
97	
98	**表 2 GPT-4 发布事件的横截面回归（被解释变量：CAR）**
99	
100	| 变量 | (1) CAR[-5,5] | (2) CAR[-5,5] | (3) CAR[-1,1] | (4) CAR[-10,10] | (5) CAR[-5,5] |
101	|---|---:|---:|---:|---:|---:|
102	| AI 暴露度（宽口径，z） | 0.0215*** | 0.0272*** | 0.0025 | 0.0342*** | |
103	| | (0.0072) | (0.0057) | (0.0020) | (0.0086) | |
104	| AI 暴露度（核心口径，z） | | | | | 0.0232** |
105	| | | | | | (0.0097) |
106	| 控制变量 | 是 | 是 | 是 | 是 | 是 |
107	| 行业固定效应 | 是 | 否 | 是 | 是 | 是 |
108	| N | 296 | 296 | 296 | 296 | 296 |
109	| R² | 0.359 | 0.271 | 0.245 | 0.399 | 0.373 |
110	
111	注：括号内为 HC1 稳健标准误；***、**、* 分别表示在 1%、5%、10% 水平上显著。
112	
113	### （二）分组比较与异常收益路径
114	
115	按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平均异常收益持续高于低暴露组，呈现明显的正向漂移。
116	
117	![图 1 GPT-4 发布前后平均异常收益：高/低 AI 暴露组](figures/fig_ar_path_gpt4.png)
118	
119	### （三）对比事件：ChatGPT 首次发布
120	
121	表 3 报告了 ChatGPT 发布事件（2022 年 11 月 30 日）的回归结果。列（1）加入行业固定效应后，AI 暴露度系数为 -0.0000（t=-0.01，p=0.991），完全不显著；列（2）不加行业固定效应时系数为 -0.0094（t=-3.01，p=0.003），显著为负；列（3）[-10,10] 窗口加入行业固定效应后仍不显著（p=0.808）。这一对比表明，ChatGPT 首次发布时，高 AI 暴露度公司相对低暴露度公司的负向表现主要来自行业层面（科技板块在 2022 年末宏观环境下面临轮动压力），而非企业层面 AI 暴露度的定价；直到 GPT-4 发布，市场才在同一行业内区分出 AI 受益者。这支持 H2。
122	
123	**表 3 ChatGPT 首次发布事件的回归结果（被解释变量：CAR）**
124	
125	| 变量 | (1) CAR[-5,5] 含行业FE | (2) CAR[-5,5] 无行业FE | (3) CAR[-10,10] 含行业FE |
126	|---|---:|---:|---:|
127	| AI 暴露度（宽口径，z） | -0.0000 | -0.0094*** | -0.0011 |
128	| | (0.0037) | (0.0031) | (0.0045) |
129	| 控制变量 | 是 | 是 | 是 |
130	| 行业固定效应 | 是 | 否 | 是 |
131	| N | 295 | 295 | 295 |
132	| R² | 0.391 | 0.251 | 0.516 |
133	
134	注：括号内为 HC1 稳健标准误；***、**、* 分别表示在 1%、5%、10% 水平上显著。
135	
136	### （四）异质性分析
137	
138	表 4 将样本按行业属性与规模分组。列（1）为科技相关行业（电子信息、电子器件、仪器仪表、传媒娱乐等，50 家），系数为 0.0167（p=0.021）；列（2）为非科技行业（246 家），系数为 0.0235（p=0.022）。列（3）与列（4）按规模中位数分组，大公司与小公司的系数分别为 0.0259（p=0.004）与 0.0282（p<0.001）。结果表明，AI 暴露度的定价效应并非仅存在于科技行业或大公司，而是在不同行业和规模的公司中普遍存在，支持 H3。
139	
140	**表 4 异质性分析（被解释变量：CAR[-5,5]）**
141	
142	| 变量 | (1) 科技行业 | (2) 非科技行业 | (3) 大公司 | (4) 小公司 |
143	|---|---:|---:|---:|---:|
144	| AI 暴露度（宽口径，z） | 0.0167** | 0.0235** | 0.0259*** | 0.0282*** |
145	| | (0.0072) | (0.0103) | (0.0089) | (0.0072) |
146	| 控制变量 | 是 | 是 | 是 | 是 |
147	| N | 50 | 246 | 148 | 148 |
148	| R² | 0.396 | 0.249 | 0.302 | 0.258 |
149	
150	注：括号内为 HC1 稳健标准误；***、**、* 分别表示在 1%、5%、10% 水平上显著。
151	
152	## 五、稳健性检验
153	
154	### （一）不同事件窗口
155	
156	表 2 列（3）显示，在较短的 [-1,1] 窗口内，AI 暴露度系数为 0.0025（p=0.201），不显著；而在 [-5,5] 与 [-10,10] 窗口内系数分别增至 0.0215 与 0.0342，且均在 1% 水平上显著。这说明市场对 GPT-4 的反应并非在发布当日一步到位，而是在随后数日内逐步扩散与消化，与图 1 中第 2 日至第 8 日高暴露组持续跑赢的形态一致。
157	
158	### （二）更换暴露度口径
159	
160	表 2 列（5）使用核心口径指标，系数为 0.0232（p=0.018），方向与显著性均与宽口径一致。核心口径中位数为 0，超过半数公司未提及核心 AI 术语，仍能得到显著结果，说明结论对指标构造方式不敏感。
161	
162	### （三）安慰剂检验
163	
164	本文选取 2022 年 6 月 15 日、8 月 17 日、9 月 15 日与 10 月 19 日四个 ChatGPT 发布之前的交易日作为安慰剂事件日，重复主回归设定。表 5 显示，四个安慰剂日期的 AI 暴露度系数均不显著（p 值分别为 0.169、0.102、0.943、0.950），且系数绝对值明显小于主回归，说明主结果并非由 AI 暴露度与收益率的固有相关性驱动。
165	
166	**表 5 安慰剂检验（被解释变量：CAR[-5,5]，含行业固定效应）**
167	
168	| 安慰剂事件日 | 系数 | 稳健标准误 | t 值 | p 值 | N |
169	|---|---:|---:|---:|---:|---:|
170	| 2022-06-15 | -0.0066 | 0.0048 | -1.38 | 0.169 | 295 |
171	| 2022-08-17 | -0.0074 | 0.0045 | -1.64 | 0.102 | 295 |
172	| 2022-09-15 | -0.0003 | 0.0036 | -0.07 | 0.943 | 296 |
173	| 2022-10-19 | -0.0004 | 0.0063 | -0.06 | 0.950 | 296 |
174	
175	注：4 个安慰剂事件样本合并后统一确定行业固定效应分组（观测数 ≥ 5 的行业单独设虚拟变量）；AI 暴露度在每个事件子样本内分别标准化。
176	
177	## 六、讨论与局限
178	
179	本文结果支持"赋能假说"：GPT-4 发布后，市场在同一行业内给予 AI 暴露度更高的公司显著更高的异常收益。可能的解释是，GPT-4 展现出的通用推理与多模态能力使投资者相信，前期在 AI 领域有技术储备或应用布局的公司能够更快实现降本增效，从而提升企业价值。相比之下，ChatGPT 首次发布时，市场尚未形成对具体受益企业的清晰判断，反应更多体现在行业层面。
180	
181	本文也存在以下局限：第一，AI 暴露度基于 2021 年年报文本词频构造，可能存在"言行不一"的度量噪声，未来可结合专利、招聘、研发投入等多维数据改进；第二，样本为 2021 年末流通市值前 300 的非金融公司，结论对中小市值公司的外推需谨慎；第三，事件研究识别的是短期市场反应，无法直接观测长期经营绩效；第四，事件日附近可能叠加其他宏观信息，本文通过行业固定效应、不同窗口与安慰剂检验缓解，但仍无法完全排除混杂因素。
182	
183	## 七、结论
184	
185	本文利用 GPT-4 发布这一外生冲击，基于自建的 A 股上市公司 AI 暴露度指标，考察了生成式 AI 冲击的企业价值效应。主要结论如下：第一，GPT-4 发布后，AI 暴露度越高的公司累计异常收益显著更高，AI 暴露度每提高一个标准差，CAR[-5,5] 提高约 2.15 个百分点；第二，该效应在不同事件窗口、不同指标口径、不同行业与规模子样本中均稳健，且通过安慰剂检验；第三，ChatGPT 首次发布时企业层面 AI 暴露度无显著定价效应，市场定价经历了从行业层面到企业层面的扩散过程。本文为理解生成式 AI 的资本市场后果提供了微观证据，也为投资者识别 AI 受益企业提供了参考。
186	
187	## 参考文献
188	
189	1. Acemoglu, D., Autor, D., Hazell, J., & Restrepo, P. (2022). Artificial Intelligence and Jobs: Evidence from Online Vacancies. *Journal of Labor Economics*, 40(S1), S293–S340.
190	2. Eloundou, T., Manning, S., Mishkin, P., & Rock, D. (2023). GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models. arXiv:2303.10130.
191	3. Felten, E., Raj, M., & Seamans, R. (2023). How will Language Modelers like ChatGPT Affect Occupations and Industries? arXiv:2303.01157.
192	4. Peng, S., Kalliamvakou, E., Cihon, P., & Demirer, M. (2023). The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv:2302.06590.
193	5. 吴非, 胡慧芷, 林慧妍, 任晓怡. (2021). 企业数字化转型与资本市场表现——来自股票流动性的经验证据. *管理世界*, 37(7), 130–144.
194	6. 袁淳, 肖土盛, 耿春晓, 盛誉. (2021). 数字化转型与企业分工：专业化还是纵向一体化. *中国工业经济*, (9), 137–155.
195	
196	## 附录：变量定义
197	
198	| 变量 | 定义 |
199	|---|---|
200	| CAR[-1,1] / CAR[-5,5] / CAR[-10,10] | 事件窗口内累计异常收益，市场模型估计 |
...[还有 8 行]
```

## [13] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "data/processed/regression_results.csv"}
```

- 工具调用 `read_file`：

```json
{"path": "code/04_regression.py"}
```

### [14] 工具返回 `read_file`

```text
1	﻿dep,key,fe,n,r2,coef,se,t,p,spec
2	car_m5p5,ai_broad_z,True,296,0.358881467627854,0.021549968192851383,0.007185607724053842,2.999046012588859,0.002708264028881748,M1_baseline_FE_m5p5
3	car_m5p5,ai_broad_z,False,296,0.27124707865828046,0.02723591844295347,0.005703763085459886,4.775078844418286,1.796368601585153e-06,M2_noFE_m5p5
4	car_m1p1,ai_broad_z,True,296,0.2452469483120132,0.002499932894974625,0.0019565062140556697,1.2777536186774887,0.20133631292749077,M3_FE_m1p1
5	car_m10p10,ai_broad_z,True,296,0.3990218483406919,0.03423825103681076,0.008618335213357385,3.972722131270269,7.105592142732264e-05,M4_FE_m10p10
6	car_m5p5,ai_z,True,296,0.3732927899045333,0.02316559768767555,0.009746207524198658,2.37688327794767,0.017459611995348782,M5_FE_core_measure
7	car_m5p5,ai_broad_z,False,296,,0.03413101366509967,,4.109734168835006,5.471159557593494e-05,M6_group_ttest_m5p5
8	car_m5p5,ai_broad_z,False,50,0.39558421279542155,0.016737162792349124,0.0072221408965346375,2.3174794056399577,0.02047763123073627,H1_tech_industry
9	car_m5p5,ai_broad_z,False,246,0.24890850637525908,0.02352492975328122,0.01029467375723948,2.28515544135023,0.022303714896075334,H2_nontech_industry
10	car_m5p5,ai_broad_z,False,148,0.3018653339591675,0.02586144921002016,0.00887330317707613,2.9145233397222707,0.0035623217057423975,H3_big_firms
11	car_m5p5,ai_broad_z,False,148,0.25834324941195674,0.028224290178079262,0.007150197079513348,3.947344368863221,7.902285353224299e-05,H4_small_firms
12	car_m5p5,ai_broad_z,True,295,0.3910382181950762,-4.295570984089636e-05,0.0037043614480252213,-0.01159598231533153,0.9907479520926069,C1_FE_m5p5
13	car_m5p5,ai_broad_z,False,295,0.25065401864733416,-0.009394357529468322,0.0031197303215416954,-3.0112723092122455,0.0026015543092034106,C2_noFE_m5p5
14	car_m10p10,ai_broad_z,True,295,0.5159662240628553,-0.0010966954210476975,0.004516684945498749,-0.24280981168293475,0.8081527343766146,C3_FE_m10p10
15	car_m5p5,ai_broad_z,True,295,0.32539757865516217,-0.006613929536159316,0.004807597248205773,-1.375724544860258,0.168906929896806,P_placebo_2022-06-15
16	car_m5p5,ai_broad_z,True,295,0.2377843760391224,-0.0073523170250055945,0.004492723858010979,-1.636494308880274,0.10173617582368026,P_placebo_2022-08-17
17	car_m5p5,ai_broad_z,True,296,0.20819897700450785,-0.0002586898018927626,0.003599880850128623,-0.07186065668910115,0.9427128004799884,P_placebo_2022-09-15
18	car_m5p5,ai_broad_z,True,296,0.446344584222097,-0.00039375671868873774,0.006290025591813412,-0.06260017752570349,0.9500848880514003,P_placebo_2022-10-19
```

### [15] 工具返回 `read_file`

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

## [16] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport subprocess, sys\ncode = r'''\nimport numpy as np, pandas as pd, statsmodels.api as sm\nfrom scipy import stats\nfrom pathlib import Path\nROOT = Path(\".\")\nRAW, PROC = ROOT/\"data\"/\"raw\", ROOT/\"data\"/\"processed\"\nCONTROLS = [\"size\",\"turnover\",\"vol\",\"momentum\",\"beta\"]\ndef zscore(s): return (s-s.mean())/s.std(ddof=1)\nev = pd.read_csv(PROC/\"event_study_gpt4.csv\")\nai = pd.read_csv(PROC/\"ai_exposure.csv\"); ai = ai[ai[\"status\"]==\"ok\"].copy()\nind = pd.read_csv(RAW/\"industry_map.csv\")\ndf = ev.merge(ai[[\"symbol\",\"ai_exposure\",\"ai_exposure_broad\"]], on=\"symbol\", how=\"inner\").merge(ind, on=\"symbol\", how=\"left\")\ndf[\"industry\"]=df[\"industry\"].fillna(\"未知\")\ndf[\"ai_broad_log\"]=np.log1p(df[\"ai_exposure_broad\"]); df[\"ai_broad_z\"]=zscore(df[\"ai_broad_log\"])\ndf[\"ai_log\"]=np.log1p(df[\"ai_exposure\"]); df[\"ai_z\"]=zscore(df[\"ai_log\"])\ndf=df.dropna(subset=CONTROLS+[\"ai_z\",\"ai_broad_z\"]).copy()\ntop=df[\"industry\"].value_counts(); top=top[top>=5].index.tolist()\ndf[\"ind_grp\"]=np.where(df[\"industry\"].isin(top), df[\"industry\"], \"其他\")\ndef fit(d, dep, key=\"ai_broad_z\", fe=True):\n    d=d.dropna(subset=[dep]+CONTROLS+[key]).copy()\n    X=d[[key]+CONTROLS].reset_index(drop=True)\n    if fe:\n        dums=pd.get_dummies(d[\"ind_grp\"],prefix=\"ind\",drop_first=True,dtype=float).reset_index(drop=True)\n        X=pd.concat([X,dums],axis=1)\n    X=sm.add_constant(X)\n    m=sm.OLS(d[dep].reset_index(drop=True),X).fit(cov_type=\"HC1\")\n    return m.nobs, m.rsquared, m.params[key], m.bse[key], m.tvalues[key], m.pvalues[key]\nfor lab,dep,key,fe in [(\"M1 CAR[-5,5] FE\",\"car_m5p5\",\"ai_broad_z\",True),\n                       (\"M2 CAR[-5,5] noFE\",\"car_m5p5\",\"ai_broad_z\",False),\n                       (\"M3 CAR[-1,1] FE\",\"car_m1p1\",\"ai_broad_z\",True),\n                       (\"M4 CAR[-10,10] FE\",\"car_m10p10\",\"ai_broad_z\",True),\n                       (\"M5 CAR[-5,5] core FE\",\"car_m5p5\",\"ai_z\",True)]:\n    n,r2,b,se,t,p = fit(df,dep,key,fe)\n    print(f\"{lab}: N={n} R2={r2:.3f} coef={b:.4f} se={se:.4f} t={t:.2f} p={p:.4f}\")\nsub=df.dropna(subset=[\"car_m5p5\"]).copy()\nmed=sub[\"ai_broad_log\"].median()\nhi=sub[sub[\"ai_broad_log\"]>med][\"car_m5p5\"]; lo=sub[sub[\"ai_broad_log\"]<=med][\"car_m5p5\"]\nt,p=stats.ttest_ind(hi,lo,equal_var=False)\nprint(f\"high N={len(hi)} mean={hi.mean()*100:.2f}%  low N={len(lo)} mean={lo.mean()*100:.2f}%  diff={(hi.mean()-lo.mean())*100:.2f}pp t={t:.2f} p={p:.4f}\")\n'''\nopen(\"_q_check.py\",\"w\").write(code)\nprint(subprocess.run([sys.executable,\"_q_check.py\"],capture_output=True,text=True))\n"}
```

### [17] 工具返回 `run_python`

```text
[exit=0]
CompletedProcess(args=['/Users/gujing/Documents/Trae-CN/temp_20261226_03/.venv/bin/python', '_q_check.py'], returncode=0, stdout='M1 CAR[-5,5] FE: N=296.0 R2=0.359 coef=0.0215 se=0.0072 t=3.00 p=0.0027\nM2 CAR[-5,5] noFE: N=296.0 R2=0.271 coef=0.0272 se=0.0057 t=4.78 p=0.0000\nM3 CAR[-1,1] FE: N=296.0 R2=0.245 coef=0.0025 se=0.0020 t=1.28 p=0.2013\nM4 CAR[-10,10] FE: N=296.0 R2=0.399 coef=0.0342 se=0.0086 t=3.97 p=0.0001\nM5 CAR[-5,5] core FE: N=296.0 R2=0.373 coef=0.0232 se=0.0097 t=2.38 p=0.0175\nhigh N=148 mean=1.55%  low N=148 mean=-1.87%  diff=3.41pp t=4.11 p=0.0001\n', stderr='')
```

## [19] 助手

## 结论：主回归支持「赋能假说」（H1），不支持「替代假说」

**核心证据（GPT-4 发布事件，2023-03-15，N=296，含控制变量与行业固定效应，HC1 稳健标准误）**

| 规格 | 系数 | 稳健标准误 | t | p |
|---|---:|---:|---:|---:|
| CAR[-5,5] 基准（列1） | **0.0215** | 0.0072 | 3.00 | 0.003 |
| CAR[-5,5] 无行业FE（列2） | 0.0272 | 0.0057 | 4.78 | <0.001 |
| CAR[-1,1]（列3） | 0.0025 | 0.0020 | 1.28 | 0.201（不显著） |
| CAR[-10,10]（列4） | 0.0342 | 0.0086 | 3.97 | <0.001 |
| CAR[-5,5] 核心口径（列5） | 0.0232 | 0.0097 | 2.38 | 0.018 |

**要点**
1. **符号为正且显著**：AI 暴露度每提高 1 个标准差，CAR[-5,5] 提高约 **2.15 个百分点**（p=0.003，1% 显著）；若为「替代假说」，系数应显著为负，实际方向相反。
2. **分组比较同向**：高暴露组 CAR[-5,5] 均值 **1.55%**，低暴露组 **-1.87%**，差异 **3.41 个百分点**（t=4.11，p=0.0001）。
3. **稳健性一致**：[-10,10] 窗口 0.0342（p<0.001）、核心口径 0.0232（p=0.018）均显著为正；4 个安慰剂事件日均不显著（p=0.169/0.102/0.943/0.950），排除固有相关性驱动。
4. **对比事件不构成反证**：ChatGPT 首次发布时含行业 FE 系数 -0.0000（p=0.991），无 FE 时 -0.0094（p=0.003），说明首次冲击的负向反应来自行业层面轮动，而非企业层面 AI 暴露度的「替代」定价；到 GPT-4 发布，市场才在同一行业内区分出 AI 受益者（支持 H2）。
5. **异质性支持 H3**：科技行业 0.0167（p=0.021）、非科技 0.0235（p=0.022）、大公司 0.0259（p=0.004）、小公司 0.0282（p<0.001），效应普遍存在。

**唯一需注意的细节**：[-1,1] 短窗口系数 0.0025（p=0.201）不显著，论文解释为市场反应在事件后数日逐步扩散消化，而非当日一步到位，不改变「赋能」的方向性结论。

（以上数值均由我重跑 `code/04_regression.py` 的回归规格从 `data/processed/` 原始数据计算得到，与论文表 2、表 4 及 `data/processed/regression_results.csv` 一致。）

---

## 最终答案

## 结论：主回归支持「赋能假说」（H1），不支持「替代假说」

**核心证据（GPT-4 发布事件，2023-03-15，N=296，含控制变量与行业固定效应，HC1 稳健标准误）**

| 规格 | 系数 | 稳健标准误 | t | p |
|---|---:|---:|---:|---:|
| CAR[-5,5] 基准（列1） | **0.0215** | 0.0072 | 3.00 | 0.003 |
| CAR[-5,5] 无行业FE（列2） | 0.0272 | 0.0057 | 4.78 | <0.001 |
| CAR[-1,1]（列3） | 0.0025 | 0.0020 | 1.28 | 0.201（不显著） |
| CAR[-10,10]（列4） | 0.0342 | 0.0086 | 3.97 | <0.001 |
| CAR[-5,5] 核心口径（列5） | 0.0232 | 0.0097 | 2.38 | 0.018 |

**要点**
1. **符号为正且显著**：AI 暴露度每提高 1 个标准差，CAR[-5,5] 提高约 **2.15 个百分点**（p=0.003，1% 显著）；若为「替代假说」，系数应显著为负，实际方向相反。
2. **分组比较同向**：高暴露组 CAR[-5,5] 均值 **1.55%**，低暴露组 **-1.87%**，差异 **3.41 个百分点**（t=4.11，p=0.0001）。
3. **稳健性一致**：[-10,10] 窗口 0.0342（p<0.001）、核心口径 0.0232（p=0.018）均显著为正；4 个安慰剂事件日均不显著（p=0.169/0.102/0.943/0.950），排除固有相关性驱动。
4. **对比事件不构成反证**：ChatGPT 首次发布时含行业 FE 系数 -0.0000（p=0.991），无 FE 时 -0.0094（p=0.003），说明首次冲击的负向反应来自行业层面轮动，而非企业层面 AI 暴露度的「替代」定价；到 GPT-4 发布，市场才在同一行业内区分出 AI 受益者（支持 H2）。
5. **异质性支持 H3**：科技行业 0.0167（p=0.021）、非科技 0.0235（p=0.022）、大公司 0.0259（p=0.004）、小公司 0.0282（p<0.001），效应普遍存在。

**唯一需注意的细节**：[-1,1] 短窗口系数 0.0025（p=0.201）不显著，论文解释为市场反应在事件后数日逐步扩散消化，而非当日一步到位，不改变「赋能」的方向性结论。

（以上数值均由我重跑 `code/04_regression.py` 的回归规格从 `data/processed/` 原始数据计算得到，与论文表 2、表 4 及 `data/processed/regression_results.csv` 一致。）
