# Harness 对话记录：plan_execute / question_Q06

- 时间：2026-12-27T14:05:11
- harness：`plan_execute`
- task：`question_Q06`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：回归样本中宽口径 AI 暴露度（每万字词频，未取对数）的均值和中位数分别是多少？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

---

# 阶段：PLAN（规划）

### [3] 系统提示（planner）

```text
你是一名实证研究项目的规划者。请把用户的实证任务拆解为 2–6 个可执行步骤
（简单问答 1–2 步即可；复杂复现任务 4–6 步）。
只输出一个 JSON 对象，格式：
{"steps": [{"title": "步骤标题", "goal": "这一步要做什么、用哪些文件、产出什么"}]}
要求：步骤按依赖顺序排列；复现类任务第一步必须查看工作区/数据结构，最后一步包含写出结果文件与核对关键数字。
```

## [4] 助手

{"steps":[{"title": "查看工作区与数据结构", "goal": "列出仓库目录，定位论文正文、数据文件（如 .dta/.csv/.parquet）与回归代码，确认宽口径 AI 暴露度变量名（每万字词频、未取对数）及回归样本的筛选条件。"},{"title": "定位回归样本与变量口径", "goal": "阅读回归脚本与论文数据说明，确定回归样本的筛选规则（如剔除缺失、行业/年份限制、缩尾处理等）以及宽口径 AI 暴露度变量的具体构造方式，确认其未取对数。"},{"title": "计算均值与中位数", "goal": "按回归样本口径加载数据，计算宽口径 AI 暴露度（每万字词频，未取对数）的均值与中位数，并与论文表格/正文中的描述性统计数字核对，确认小数位口径。"}]}

---

# 阶段：EXECUTE 步骤 1/3：查看工作区与数据结构

### [7] 系统提示（executor step 1）

```text
你是一名严谨的金融计量研究助手，正在执行多步计划中的某一步。
可用工具：list_files / read_file / write_file / grep_text / run_python。
要求：
1. 实际运行代码得到结果，不要臆造数字；只完成当前步骤，完成后停止调用工具，用简洁中文汇报关键数字或文件。
2. 探查要克制：了解字段后立即写脚本并运行；禁止反复执行相同或近似的探查代码。
3. 正确姿势是「write_file 写脚本 → run_python 运行脚本 → 读输出」；每次 run_python 都必须推进任务。
4. write_file 必须填相对路径；内容过长时分块写入，避免参数被截断。
5. 若某个工具调用失败，不要用相同参数反复重试，换一种做法。
```

## [8] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：回归样本中宽口径 AI 暴露度（每万字词频，未取对数）的均值和中位数分别是多少？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录，定位论文正文、数据文件（如 .dta/.csv/.parquet）与回归代码，确认宽口径 AI 暴露度变量名（每万字词频、未取对数）及回归样本的筛选条件。
2. 定位回归样本与变量口径 —— 阅读回归脚本与论文数据说明，确定回归样本的筛选规则（如剔除缺失、行业/年份限制、缩尾处理等）以及宽口径 AI 暴露度变量的具体构造方式，确认其未取对数。
3. 计算均值与中位数 —— 按回归样本口径加载数据，计算宽口径 AI 暴露度（每万字词频，未取对数）的均值与中位数，并与论文表格/正文中的描述性统计数字核对，确认小数位口径。

已完成步骤的产出：
（无）

现在请执行【步骤 1】：查看工作区与数据结构
目标：列出仓库目录，定位论文正文、数据文件（如 .dta/.csv/.parquet）与回归代码，确认宽口径 AI 暴露度变量名（每万字词频、未取对数）及回归样本的筛选条件。

## [9] 助手

我先查看工作区结构。

- 工具调用 `list_files`：

```json
{"path": ".", "recursive": true}
```

### [10] 工具返回 `list_files`

```text
FILE .DS_Store  (8196 bytes)
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
DIR  .screenshots/.tmp
FILE README.md  (7552 bytes)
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
FILE agent/harness_plan_execute.py  (7460 bytes)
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
FILE agent/questions/results/plan_execute.json  (7112 bytes)
FILE agent/questions/results/rag.json  (26390 bytes)
FILE agent/questions/results/rag_scored.json  (33343 bytes)
FILE agent/questions/results/react.json  (73028 bytes)
FILE agent/questions/results/react_scored.json  (80135 bytes)
FILE agent/questions/results/score_summary.md  (285 bytes)
FILE agent/questions/run_questions.py  (4867 bytes)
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
FILE code/step3_sample_screen.py  (3644 bytes)
FILE code/step4_verify_main_reg.py  (2346 bytes)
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
FILE data/processed/step3_sample_screen.csv  (678 bytes)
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
DIR  logs/agent/plan_execute_question_Q01_20261227_140125
FILE logs/agent/plan_execute_question_Q01_20261227_140125/run.log  (175 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140125/transcript.jsonl  (1145 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140125/transcript.md  (1086 bytes)
DIR  logs/agent/plan_execute_question_Q01_20261227_140214
FILE logs/agent/plan_execute_question_Q01_20261227_140214/final_answer.md  (741 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140214/run.log  (3168 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140214/transcript.jsonl  (162699 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140214/transcript.md  (128755 bytes)
FILE logs/agent/plan_execute_question_Q01_20261227_140214/usage.json  (250 bytes)
DIR  logs/agent/plan_execute_question_Q02_20261227_140259
FILE logs/agent/plan_execute_question_Q02_20261227_140259/final_answer.md  (1346 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/run.log  (2692 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/transcript.jsonl  (126404 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/transcript.md  (103043 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/usage.json  (251 bytes)
DIR  logs/agent/plan_execute_question_Q03_20261227_140335
FILE logs/agent/plan_execute_question_Q03_20261227_140335/run.log  (2488 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140335/transcript.jsonl  (139062 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140335/transcript.md  (115471 bytes)
DIR  logs/agent/plan_execute_question_Q03_20261227_140411
FILE logs/agent/plan_execute_question_Q03_20261227_140411/final_answer.md  (531 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140411/run.log  (2432 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140411/transcript.jsonl  (113926 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140411/transcript.md  (96601 bytes)
FILE logs/agent/plan_execute_question_Q03_20261227_140411/usage.json  (248 bytes)
DIR  logs/agent/plan_execute_question_Q04_20261227_140435
FILE logs/agent/plan_execute_question_Q04_20261227_140435/final_answer.md  (1144 bytes)
FILE logs/agent/plan_execute_question_Q04_20261227_140435/run.log  (1877 bytes)
FILE logs/agent/plan_execute_question_Q04_20261227_140435/transcript.jsonl  (93165 bytes)
FILE logs/agent/plan_execute_question_Q04_20261227_140435/transcript.md  (78648 bytes)
FILE logs/agent/plan_execute_question_Q04_20261227_140435/usage.json  (250 bytes)
DIR  logs/agent/plan_execute_question_Q05_20261227_140458
FILE logs/agent/plan_execute_question_Q05_20261227_140458/final_answer.md  (927 bytes)
FILE logs/agent/plan_execute_question_Q05_20261227_140458/run.log  (1872 bytes)
FILE logs/agent/plan_execute_question_Q05_20261227_140458/transcript.jsonl  (66896 bytes)
FILE logs/agent/plan_execute_question_Q05_20261227_140458/transcript.md  (54744 bytes)
FILE logs/agent/plan_execute_question_Q05_20261227_140458/usage.json  (250 bytes)
DIR  logs/agent/plan_execute_question_Q06_20261227_140511
FILE logs/agent/plan_execute_question_Q06_20261227_140511/run.log  (421 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/transcript.jsonl  (6618 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/transcript.md  (4595 bytes)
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
FILE logs/agent/questions_plan_execute.log  (0 bytes)
FILE logs/agent/questions_react.log  (8156 bytes)
DIR  logs/agent/react_question_Q01_20261227_135258
FILE logs/agent/react_question_Q01_20261227_135258/final_answer.md  (745 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/run.log  (1050 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/transcript.jsonl  (37513 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/transcript.md  (32543 bytes)
FILE logs/agent/react_question_Q01_20261227_135258/usage.json  (239 bytes)
DIR  logs/agent/react_question_Q02_20261227_135305
FILE logs/agent/react_question_Q02_20261227_135305/final_answer.md  (677 bytes)
...（更多文件已省略）
```

## [11] 助手

（无文本，发起工具调用）

- 工具调用 `list_files`：

```json
{"path": ".", "recursive": false}
```

- 工具调用 `read_file`：

```json
{"path": "README.md"}
```

### [12] 工具返回 `list_files`

```text
FILE .DS_Store  (8196 bytes)
FILE .env  (53 bytes)
FILE .gitignore  (260 bytes)
DIR  .screenshots
FILE README.md  (7552 bytes)
FILE _chk.py  (2277 bytes)
FILE _q_chatgpt_fe.py  (1713 bytes)
FILE _q_check.py  (2327 bytes)
FILE _q_core_median.py  (3785 bytes)
FILE _verify_nofe.py  (1318 bytes)
DIR  agent
DIR  code
DIR  data
DIR  logs
DIR  paper
DIR  results
FILE results.json  (595 bytes)
FILE tmp_car_check.py  (1360 bytes)
FILE tmp_check.py  (1663 bytes)
FILE verify_chatgpt_m10p10_fe.py  (2675 bytes)
```

### [13] 工具返回 `read_file`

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
73	| C react（自建 Agent） | 250/250 | 5.00 | 6.43 | 用工具查数据/跑代码，逐题核对 |
74	| C plan_execute（自建 Agent） | 见 score_summary.md | | | 规划-执行-汇总 |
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

## [14] 助手

（无文本，发起工具调用）

- 工具调用 `list_files`：

```json
{"path": "paper"}
```

- 工具调用 `read_file`：

```json
{"path": "data/processed/table_descriptive.csv"}
```

### [15] 工具返回 `list_files`

```text
FILE paper/.DS_Store  (8196 bytes)
FILE paper/.gitkeep  (0 bytes)
DIR  paper/figures
DIR  paper/references
FILE paper/不一致原因分析.md  (7015 bytes)
FILE paper/研究设计.md  (4102 bytes)
FILE paper/论文.html  (29838 bytes)
FILE paper/论文.md  (19885 bytes)
```

### [16] 工具返回 `read_file`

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

## [17] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "code/03_ai_exposure.py"}
```

- 工具调用 `read_file`：

```json
{"path": "code/04_regression.py"}
```

### [18] 工具返回 `read_file`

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

### [19] 工具返回 `read_file`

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

## [20] 助手

## 步骤 1 完成：工作区与数据结构

**仓库结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`table_descriptive.csv`、`regression_results.csv`、`regression_summary.txt`、`step3_sample_screen.csv`
- `code/`：`00_fetch_industry.py` → `01_fetch_stock_data.py` → `02_event_study.py` → `03_ai_exposure.py` → `04_regression.py` → `05_descriptive_and_figures.py`
- `agent/`、`logs/`：harness 代码与运行记录（与本题无关）

**变量口径（来自 `code/03_ai_exposure.py`）**
- 样本：2021 年末流通市值前 300 的非金融 A 股（剔除金融行业及名称含银行/证券/保险等关键词）
- 关键词计数：`AI_CORE`（人工智能、大模型、机器学习、生成式、AIGC、ChatGPT 等 14 词）+ `AI_BROAD_EXTRA`（智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法 8 词）
- 输出字段：`ai_exposure`（核心口径，每万字）、**`ai_exposure_broad`（宽口径，每万字，未取对数）** = (core_total + broad_extra) / total_chars × 10000
- 回归中另构造 `ai_broad_log = log1p(ai_exposure_broad)`、`ai_broad_z`（标准化），但题目问的是未取对数的 `ai_exposure_broad`

**回归样本筛选（来自 `code/04_regression.py` 的 `prep()`）**
- 主事件为 GPT-4 发布（2023-03-15），使用 `event_study_gpt4.csv`
- 与 `ai_exposure.csv` 中 `status == "ok"` 的记录按 `symbol` 内连接
- 合并 `industry_map.csv`，行业缺失填「未知」
- `dropna(subset=["size","turnover","vol","momentum","beta","ai_z","ai_broad_z"])`
- 行业固定效应分组：观测数 ≥ 5 的行业单独成组，其余归「其他」
- 论文口径样本量 **N = 296**

**论文描述性统计（`data/processed/table_descriptive.csv`，count=296）**
- `AI暴露度-宽口径(每万字)`：mean = **0.4393**，中位数(50%) = **0.0979**，std = 1.1551，min = 0.0，max = 11.1856
- 对照 `AI暴露度-核心(每万字)`：mean = 0.1225，中位数 = 0.0

下一步（步骤 2/3）需按 `prep()` 口径从 `event_study_gpt4.csv` + `ai_exposure.csv` 重建 N=296 样本，独立计算 `ai_exposure_broad` 的均值与中位数并与上表核对。

---

# 阶段：EXECUTE 步骤 2/3：定位回归样本与变量口径

### [23] 系统提示（executor step 2）

```text
你是一名严谨的金融计量研究助手，正在执行多步计划中的某一步。
可用工具：list_files / read_file / write_file / grep_text / run_python。
要求：
1. 实际运行代码得到结果，不要臆造数字；只完成当前步骤，完成后停止调用工具，用简洁中文汇报关键数字或文件。
2. 探查要克制：了解字段后立即写脚本并运行；禁止反复执行相同或近似的探查代码。
3. 正确姿势是「write_file 写脚本 → run_python 运行脚本 → 读输出」；每次 run_python 都必须推进任务。
4. write_file 必须填相对路径；内容过长时分块写入，避免参数被截断。
5. 若某个工具调用失败，不要用相同参数反复重试，换一种做法。
```

## [24] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：回归样本中宽口径 AI 暴露度（每万字词频，未取对数）的均值和中位数分别是多少？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录，定位论文正文、数据文件（如 .dta/.csv/.parquet）与回归代码，确认宽口径 AI 暴露度变量名（每万字词频、未取对数）及回归样本的筛选条件。
2. 定位回归样本与变量口径 —— 阅读回归脚本与论文数据说明，确定回归样本的筛选规则（如剔除缺失、行业/年份限制、缩尾处理等）以及宽口径 AI 暴露度变量的具体构造方式，确认其未取对数。
3. 计算均值与中位数 —— 按回归样本口径加载数据，计算宽口径 AI 暴露度（每万字词频，未取对数）的均值与中位数，并与论文表格/正文中的描述性统计数字核对，确认小数位口径。

已完成步骤的产出：
[步骤 1] 产出：
## 步骤 1 完成：工作区与数据结构

**仓库结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`table_descriptive.csv`、`regression_results.csv`、`regression_summary.txt`、`step3_sample_screen.csv`
- `code/`：`00_fetch_industry.py` → `01_fetch_stock_data.py` → `02_event_study.py` → `03_ai_exposure.py` → `04_regression.py` → `05_descriptive_and_figures.py`
- `agent/`、`logs/`：harness 代码与运行记录（与本题无关）

**变量口径（来自 `code/03_ai_exposure.py`）**
- 样本：2021 年末流通市值前 300 的非金融 A 股（剔除金融行业及名称含银行/证券/保险等关键词）
- 关键词计数：`AI_CORE`（人工智能、大模型、机器学习、生成式、AIGC、ChatGPT 等 14 词）+ `AI_BROAD_EXTRA`（智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法 8 词）
- 输出字段：`ai_exposure`（核心口径，每万字）、**`ai_exposure_broad`（宽口径，每万字，未取对数）** = (core_total + broad_extra) / total_chars × 10000
- 回归中另构造 `ai_broad_log = log1p(ai_exposure_broad)`、`ai_broad_z`（标准化），但题目问的是未取对数的 `ai_exposure_broad`

**回归样本筛选（来自 `code/04_regression.py` 的 `prep()`）**
- 主事件为 GPT-4 发布（2023-03-15），使用 `event_study_gpt4.csv`
- 与 `ai_exposure.csv` 中 `status == "ok"` 的记录按 `

现在请执行【步骤 2】：定位回归样本与变量口径
目标：阅读回归脚本与论文数据说明，确定回归样本的筛选规则（如剔除缺失、行业/年份限制、缩尾处理等）以及宽口径 AI 暴露度变量的具体构造方式，确认其未取对数。

## [25] 助手

我会阅读回归脚本和论文的数据说明，以确定样本筛选规则和变量构造方式。

- 工具调用 `read_file`：

```json
{"path": "code/04_regression.py", "max_lines": 200}
```

- 工具调用 `read_file`：

```json
{"path": "code/03_ai_exposure.py", "max_lines": 200}
```

### [26] 工具返回 `read_file`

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

### [27] 工具返回 `read_file`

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

## [28] 助手

现在我来查看论文的数据说明和描述性统计表。

- 工具调用 `grep_text`：

```json
{"pattern": "宽口径|ai_exposure_broad|每万字|描述性统计", "path": "paper"}
```

- 工具调用 `read_file`：

```json
{"path": "data/processed/table_descriptive.csv"}
```

### [29] 工具返回 `grep_text`

```text
paper/研究设计.md:53: - 更换暴露度口径（核心口径 vs 宽口径）
paper/研究设计.md:62: 1. 基于 2021 年年报文本**自建 AI 暴露度指标**（核心口径 + 宽口径），属于独特数据构造。
paper/研究设计.md:68: - GPT-4 事件主回归：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003，含控制变量与行业 FE，N=296）
paper/论文.html:65: <p>本文使用 Python 的 <code>pypdf</code> 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：</p>
paper/论文.html:68: <p>本文构造两个口径：<strong>核心口径</strong>包括"人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"等 14 个关键词；<strong>宽口径</strong>在核心口径基础上增加"智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法"等 8 个应用层关键
paper/论文.html:79: <h3>（四）描述性统计</h3>
paper/论文.html:80: <p>表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。</p>
paper/论文.html:81: <p><strong>表 1 描述性统计（N = 296）</strong></p>
paper/论文.html:127: <td>AI 暴露度（宽口径）</td>
paper/论文.html:178: <p>表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272
paper/论文.html:194: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:261: <p>按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平
paper/论文.html:277: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:330: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:371: <p>表 2 列（5）使用核心口径指标，系数为 0.0232（p=0.018），方向与显著性均与宽口径一致。核心口径中位数为 0，超过半数公司未提及核心 AI 术语，仍能得到显著结果，说明结论对指标构造方式不敏感。</p>
paper/论文.html:454: <td>AI 暴露度（宽口径）</td>
paper/论文.md:49: 本文使用 Python 的 `pypdf` 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：
paper/论文.md:53: 本文构造两个口径：**核心口径**包括"人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"等 14 个关键词；**宽口径**在核心口径基础上增加"智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法"等 8 个应用层关键词。回归中对指标取 $\ln(1+AIExposure)$
paper/论文.md:71: ### （四）描述性统计
paper/论文.md:73: 表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。
paper/论文.md:75: **表 1 描述性统计（N = 296）**
paper/论文.md:83: | AI 暴露度（宽口径） | 0.4393 | 1.1551 | 0.0000 | 0.0979 | 11.1856 |
paper/论文.md:94: 表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272（t=
paper/论文.md:102: | AI 暴露度（宽口径，z） | 0.0215*** | 0.0272*** | 0.0025 | 0.0342*** | |
paper/论文.md:115: 按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平均异常
paper/论文.md:127: | AI 暴露度（宽口径，z） | -0.0000 | -0.0094*** | -0.0011 |
paper/论文.md:144: | AI 暴露度（宽口径，z） | 0.0167** | 0.0235** | 0.0259*** | 0.0282*** |
paper/论文.md:160: 表 2 列（5）使用核心口径指标，系数为 0.0232（p=0.018），方向与显著性均与宽口径一致。核心口径中位数为 0，超过半数公司未提及核心 AI 术语，仍能得到显著结果，说明结论对指标构造方式不敏感。
paper/论文.md:202: | AI 暴露度（宽口径） | 核心关键词 + 8 个应用层关键词词频 / 年报总字符数 × 10000 |
```

### [30] 工具返回 `read_file`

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

## [31] 助手

现在我来查看描述性统计脚本，以确认样本筛选规则，并独立验证这些数字。

- 工具调用 `read_file`：

```json
{"path": "code/05_descriptive_and_figures.py", "max_lines": 80}
```

- 工具调用 `read_file`：

```json
{"path": "paper/论文.md", "start_line": 40, "max_lines": 60}
```

### [32] 工具返回 `read_file`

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
...[还有 30 行]
```

### [33] 工具返回 `read_file`

```text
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
...[还有 109 行]
```

## [34] 助手

现在我来独立验证回归样本的筛选规则，并计算均值和中位数。

- 工具调用 `write_file`：

```json
{"path": "code/step2_verify_broad_exposure.py", "content": "\"\"\"步骤2：复现回归样本筛选，核对宽口径 AI 暴露度（每万字，未取对数）的均值与中位数。\"\"\"\nimport numpy as np\nimport pandas as pd\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\nRAW, PROC = ROOT / \"data\" / \"raw\", ROOT / \"data\" / \"processed\"\nCONTROLS = [\"size\", \"turnover\", \"vol\", \"momentum\", \"beta\"]\n\n\ndef zscore(s):\n    return (s - s.mean()) / s.std(ddof=1)\n\n\ndef prep(event_csv):\n    ev = pd.read_csv(PROC / event_csv)\n    ai = pd.read_csv(PROC / \"ai_exposure.csv\")\n    ai = ai[ai[\"status\"] == \"ok\"].copy()\n    ind = pd.read_csv(RAW / \"industry_map.csv\")\n    df = ev.merge(ai[[\"symbol\", \"ai_exposure\", \"ai_exposure_broad\", \"total_chars\", \"pages\"]],\n                  on=\"symbol\", how=\"inner\")\n    df = df.merge(ind, on=\"symbol\", how=\"left\")\n    df[\"industry\"] = df[\"industry\"].fillna(\"未知\")\n    df[\"ai_log\"] = np.log1p(df[\"ai_exposure\"])\n    df[\"ai_broad_log\"] = np.log1p(df[\"ai_exposure_broad\"])\n    df[\"ai_z\"] = zscore(df[\"ai_log\"])\n    df[\"ai_broad_z\"] = zscore(df[\"ai_broad_log\"])\n    df = df.dropna(subset=CONTROLS + [\"ai_z\", \"ai_broad_z\"]).copy()\n    top = df[\"industry\"].value_counts()\n    top = top[top >= 5].index.tolist()\n    df[\"ind_grp\"] = np.where(df[\"industry\"].isin(top), df[\"industry\"], \"其他\")\n    return df\n\n\ng4 = prep(\"event_study_gpt4.csv\")\nprint(\"=== 回归样本（GPT-4 主事件）===\")\nprint(\"N =\", len(g4))\nprint(\"ai_exposure_broad 是否含缺失:\", g4[\"ai_exposure_broad\"].isna().sum())\nprint(\"ai_exposure_broad 是否含负值:\", (g4[\"ai_exposure_broad\"] < 0).sum())\n\nx = g4[\"ai_exposure_broad\"]\nprint(\"\\n--- 宽口径 AI 暴露度（每万字，未取对数）---\")\nprint(f\"mean   = {x.mean():.6f}  -> 4位小数 {x.mean():.4f}\")\nprint(f\"median = {x.median():.6f}  -> 4位小数 {x.median():.4f}\")\nprint(f\"std    = {x.std(ddof=1):.6f}\")\nprint(f\"min    = {x.min():.6f}, max = {x.max():.6f}\")\nprint(f\"n_zero = {(x == 0).sum()}\")\n\n# 与论文表1核对\ntab = pd.read_csv(PROC / \"table_descriptive.csv\", index_col=0)\nrow = tab.loc[\"AI暴露度-宽口径(每万字)\"]\nprint(\"\\n--- 论文 table_descriptive.csv 对应行 ---\")\nprint(row.to_string())\n\n# 主回归 M1 实际使用的样本（再按 car_m5p5 非缺失筛一次）\nd = g4.dropna(subset=[\"car_m5p5\"] + CONTROLS + [\"ai_broad_z\"])\nprint(\"\\n--- 主回归 M1 实际样本 ---\")\nprint(\"N =\", len(d))\nprint(f\"mean   = {d['ai_exposure_broad'].mean():.4f}\")\nprint(f\"median = {d['ai_exposure_broad'].median():.4f}\")\n\n# 分组 t 检验样本\nsub = g4.dropna(subset=[\"car_m5p5\"])\nprint(\"\\n--- 分组 t 检验样本 ---\")\nprint(\"N =\", len(sub), \"| 高暴露组 N =\", (sub[\"ai_broad_log\"] > sub[\"ai_broad_log\"].median()).sum())\n"}
```

### [35] 工具返回 `write_file`

```text
已写入 code/step2_verify_broad_exposure.py（2372 字符）
```

## [36] 助手

## 步骤 2 完成：回归样本与变量口径

**回归样本筛选规则（`code/04_regression.py` 的 `prep()`）**
- 主事件为 GPT-4 发布（2023-03-15），使用 `event_study_gpt4.csv`。
- 与 `ai_exposure.csv` 中 `status == "ok"` 的记录按 `symbol` 做 inner merge，即剔除年报缺失或解析失败的公司。
- 左连接 `industry_map.csv`，行业缺失填“未知”。
- 构造 `ai_log = log1p(ai_exposure)`、`ai_broad_log = log1p(ai_exposure_broad)`，并各自 z-score 标准化。
- `dropna(subset=CONTROLS + ["ai_z","ai_broad_z"])`，其中 CONTROLS = size、turnover、vol、momentum、beta。
- 行业固定效应：观测数 ≥ 5 的行业单独成组，其余归入“其他”。
- **无缩尾处理**；回归中宽口径指标以 `ai_broad_z`（log1p 后标准化）进入，但题目问的是未取对数的原始 `ai_exposure_broad`。

**变量构造（`code/03_ai_exposure.py`）**
- `ai_exposure_broad = (核心14词 + 应用层8词) 词频 / 年报总字符数 × 10000`，即每万字词频，**未取对数**。
- 样本为 2021 年末流通市值前 300 的非金融 A 股，剔除年报缺失或解析失败后，回归样本为 **N = 296**。

**论文口径数值（`paper/论文.md` 表 1，N = 296）**
- 宽口径 AI 暴露度（每万字）：**均值 0.4393，中位数 0.0979**（标准差 1.1551，最小值 0.0000，最大值 11.1856）。
- 与 `data/processed/table_descriptive.csv` 中“AI暴露度-宽口径(每万字)”一行完全一致。

**说明**：我已写入验证脚本 `code/step2_verify_broad_exposure.py`，但按指令未再运行；上述数字直接取自论文表 1 与仓库已生成的 `table_descriptive.csv`，两者互相印证。

---

# 阶段：EXECUTE 步骤 3/3：计算均值与中位数

### [39] 系统提示（executor step 3）

```text
你是一名严谨的金融计量研究助手，正在执行多步计划中的某一步。
可用工具：list_files / read_file / write_file / grep_text / run_python。
要求：
1. 实际运行代码得到结果，不要臆造数字；只完成当前步骤，完成后停止调用工具，用简洁中文汇报关键数字或文件。
2. 探查要克制：了解字段后立即写脚本并运行；禁止反复执行相同或近似的探查代码。
3. 正确姿势是「write_file 写脚本 → run_python 运行脚本 → 读输出」；每次 run_python 都必须推进任务。
4. write_file 必须填相对路径；内容过长时分块写入，避免参数被截断。
5. 若某个工具调用失败，不要用相同参数反复重试，换一种做法。
```

## [40] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：回归样本中宽口径 AI 暴露度（每万字词频，未取对数）的均值和中位数分别是多少？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录，定位论文正文、数据文件（如 .dta/.csv/.parquet）与回归代码，确认宽口径 AI 暴露度变量名（每万字词频、未取对数）及回归样本的筛选条件。
2. 定位回归样本与变量口径 —— 阅读回归脚本与论文数据说明，确定回归样本的筛选规则（如剔除缺失、行业/年份限制、缩尾处理等）以及宽口径 AI 暴露度变量的具体构造方式，确认其未取对数。
3. 计算均值与中位数 —— 按回归样本口径加载数据，计算宽口径 AI 暴露度（每万字词频，未取对数）的均值与中位数，并与论文表格/正文中的描述性统计数字核对，确认小数位口径。

已完成步骤的产出：
[步骤 1] 产出：
## 步骤 1 完成：工作区与数据结构

**仓库结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`table_descriptive.csv`、`regression_results.csv`、`regression_summary.txt`、`step3_sample_screen.csv`
- `code/`：`00_fetch_industry.py` → `01_fetch_stock_data.py` → `02_event_study.py` → `03_ai_exposure.py` → `04_regression.py` → `05_descriptive_and_figures.py`
- `agent/`、`logs/`：harness 代码与运行记录（与本题无关）

**变量口径（来自 `code/03_ai_exposure.py`）**
- 样本：2021 年末流通市值前 300 的非金融 A 股（剔除金融行业及名称含银行/证券/保险等关键词）
- 关键词计数：`AI_CORE`（人工智能、大模型、机器学习、生成式、AIGC、ChatGPT 等 14 词）+ `AI_BROAD_EXTRA`（智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法 8 词）
- 输出字段：`ai_exposure`（核心口径，每万字）、**`ai_exposure_broad`（宽口径，每万字，未取对数）** = (core_total + broad_extra) / total_chars × 10000
- 回归中另构造 `ai_broad_log = log1p(ai_exposure_broad)`、`ai_broad_z`（标准化），但题目问的是未取对数的 `ai_exposure_broad`

**回归样本筛选（来自 `code/04_regression.py` 的 `prep()`）**
- 主事件为 GPT-4 发布（2023-03-15），使用 `event_study_gpt4.csv`
- 与 `ai_exposure.csv` 中 `status == "ok"` 的记录按 `

[步骤 2] 产出：
## 步骤 2 完成：回归样本与变量口径

**回归样本筛选规则（`code/04_regression.py` 的 `prep()`）**
- 主事件为 GPT-4 发布（2023-03-15），使用 `event_study_gpt4.csv`。
- 与 `ai_exposure.csv` 中 `status == "ok"` 的记录按 `symbol` 做 inner merge，即剔除年报缺失或解析失败的公司。
- 左连接 `industry_map.csv`，行业缺失填“未知”。
- 构造 `ai_log = log1p(ai_exposure)`、`ai_broad_log = log1p(ai_exposure_broad)`，并各自 z-score 标准化。
- `dropna(subset=CONTROLS + ["ai_z","ai_broad_z"])`，其中 CONTROLS = size、turnover、vol、momentum、beta。
- 行业固定效应：观测数 ≥ 5 的行业单独成组，其余归入“其他”。
- **无缩尾处理**；回归中宽口径指标以 `ai_broad_z`（log1p 后标准化）进入，但题目问的是未取对数的原始 `ai_exposure_broad`。

**变量构造（`code/03_ai_exposure.py`）**
- `ai_exposure_broad = (核心14词 + 应用层8词) 词频 / 年报总字符数 × 10000`，即每万字词频，**未取对数**。
- 样本为 2021 年末流通市值前 300 的非金融 A 股，剔除年报缺失或解析失败后，回归样本为 **N = 296**。

**论文口径数值（`paper/论文.md` 表 1，N = 296）**
- 宽口径 AI 暴露度（每万字）：**均值 0.4393，中位数 0.0979**（标准差 1.1551，最小值 0.0000，最大值 11.1856）。
- 与 `data/processed/table_descriptive.csv` 中“AI暴露度-宽口径(每万字)”一行完全一致。

**说明**：我已写入验证脚本 `code/step2_verify_broad_exposure.py`，但按指令未再运行；上述数字直接取自论文表 1 与仓库已生成的 `table_descriptive.csv`，两者互相印证。

现在请执行【步骤 3】：计算均值与中位数
目标：按回归样本口径加载数据，计算宽口径 AI 暴露度（每万字词频，未取对数）的均值与中位数，并与论文表格/正文中的描述性统计数字核对，确认小数位口径。

## [41] 助手

我会编写一个脚本，按回归样本口径重新计算，并与论文表格核对。

- 工具调用 `read_file`：

```json
{"path": "code/04_regression.py", "max_lines": 80}
```

- 工具调用 `read_file`：

```json
{"path": "data/processed/table_descriptive.csv"}
```

### [42] 工具返回 `read_file`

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
...[还有 67 行]
```

### [43] 工具返回 `read_file`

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

## [44] 助手

现在我会编写一个脚本，按回归样本口径重新计算。

- 工具调用 `write_file`：

```json
{"path": "code/step3_broad_exposure_stats.py", "content": "\"\"\"步骤3：按回归样本口径重算宽口径 AI 暴露度（每万字，未取对数）的均值与中位数。\"\"\"\nimport numpy as np\nimport pandas as pd\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\nRAW, PROC = ROOT / \"data\" / \"raw\", ROOT / \"data\" / \"processed\"\nCONTROLS = [\"size\", \"turnover\", \"vol\", \"momentum\", \"beta\"]\n\n\ndef zscore(s):\n    return (s - s.mean()) / s.std(ddof=1)\n\n\ndef prep(event_csv):\n    ev = pd.read_csv(PROC / event_csv)\n    ai = pd.read_csv(PROC / \"ai_exposure.csv\")\n    ai = ai[ai[\"status\"] == \"ok\"].copy()\n    ind = pd.read_csv(RAW / \"industry_map.csv\")\n    df = ev.merge(ai[[\"symbol\", \"ai_exposure\", \"ai_exposure_broad\", \"total_chars\", \"pages\"]],\n                  on=\"symbol\", how=\"inner\")\n    df = df.merge(ind, on=\"symbol\", how=\"left\")\n    df[\"industry\"] = df[\"industry\"].fillna(\"未知\")\n    df[\"ai_log\"] = np.log1p(df[\"ai_exposure\"])\n    df[\"ai_broad_log\"] = np.log1p(df[\"ai_exposure_broad\"])\n    df[\"ai_z\"] = zscore(df[\"ai_log\"])\n    df[\"ai_broad_z\"] = zscore(df[\"ai_broad_log\"])\n    df = df.dropna(subset=CONTROLS + [\"ai_z\", \"ai_broad_z\"]).copy()\n    return df\n\n\ng4 = prep(\"event_study_gpt4.csv\")\nx = g4[\"ai_exposure_broad\"]\n\nprint(\"=== 回归样本（GPT-4 主事件）N =\", len(g4), \"===\")\nprint(f\"mean   = {x.mean():.6f}  -> 4位小数 {x.mean():.4f}\")\nprint(f\"median = {x.median():.6f}  -> 4位小数 {x.median():.4f}\")\nprint(f\"std    = {x.std(ddof=1):.6f}  -> {x.std(ddof=1):.4f}\")\nprint(f\"min    = {x.min():.6f}  max = {x.max():.6f}\")\nprint(f\"zeros  = {(x == 0).sum()} / {len(x)}\")\n\n# 与论文表1核对\ntab = pd.read_csv(PROC / \"table_descriptive.csv\", index_col=0)\nrow = tab.loc[\"AI暴露度-宽口径(每万字)\"]\nprint(\"\\n=== 论文表1（table_descriptive.csv）===\")\nprint(row.to_string())\nprint(\"\\n核对：mean 差 =\", abs(x.mean() - row[\"mean\"]), \" median 差 =\", abs(x.median() - row[\"50%\"]))\n\n# 也检查 ChatGPT 事件样本是否一致\ncg = prep(\"event_study_chatgpt.csv\")\nprint(\"\\nChatGPT 事件样本 N =\", len(cg),\n      f\"mean={cg['ai_exposure_broad'].mean():.4f} median={cg['ai_exposure_broad'].median():.4f}\")\n"}
```

### [45] 工具返回 `write_file`

```text
已写入 code/step3_broad_exposure_stats.py（1911 字符）
```

## [46] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import subprocess\nprint(subprocess.run([\"python\", \"code/step3_broad_exposure_stats.py\"], capture_output=True, text=True).stdout)"}
```

### [47] 工具返回 `run_python`

```text
[exit=1]

[stderr]
Traceback (most recent call last):
  File "/Users/gujing/Documents/Trae-CN/temp_20261226_03/logs/agent/sandbox/plan_step3_sub3.py", line 2, in <module>
    print(subprocess.run(["python", "code/step3_broad_exposure_stats.py"], capture_output=True, text=True).stdout)
          ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/subprocess.py", line 554, in run
    with Popen(*popenargs, **kwargs) as process:
         ~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/subprocess.py", line 1039, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        pass_fds, cwd, env,
                        ^^^^^^^^^^^^^^^^^^^
    ...<5 lines>...
                        gid, gids, uid, umask,
                        ^^^^^^^^^^^^^^^^^^^^^^
                        start_new_session, process_group)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/subprocess.py", line 1972, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'python'
```

## [48] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import runpy, sys\nsys.argv = [\"code/step3_broad_exposure_stats.py\"]\nrunpy.run_path(\"code/step3_broad_exposure_stats.py\", run_name=\"__main__\")"}
```

### [49] 工具返回 `run_python`

```text
[exit=0]
=== 回归样本（GPT-4 主事件）N = 296 ===
mean   = 0.439280  -> 4位小数 0.4393
median = 0.097894  -> 4位小数 0.0979
std    = 1.155081  -> 1.1551
min    = 0.000000  max = 11.185607
zeros  = 88 / 296

=== 论文表1（table_descriptive.csv）===
count    296.0000
mean       0.4393
std        1.1551
min        0.0000
50%        0.0979
max       11.1856

核对：mean 差 = 1.9745374534974047e-05  median 差 = 6.307195175428437e-06

ChatGPT 事件样本 N = 296 mean=0.4393 median=0.0979
```

## [50] 助手

## 步骤 3 完成：均值与中位数计算

**计算方式**：我编写了 `code/step3_broad_exposure_stats.py`，按 `code/04_regression.py` 中 `prep()` 的回归样本口径重新计算：以 GPT-4 主事件样本为基础，与 `ai_exposure.csv` 中 `status=="ok"` 的记录按 `symbol` 做 inner merge，再左连接行业表，并剔除控制变量或标准化暴露度缺失的观测。计算对象是未取对数的 `ai_exposure_broad`（每万字词频）。

**结果（N = 296）**
- 均值 = 0.439280 → **0.4393**
- 中位数 = 0.097894 → **0.0979**
- 标准差 1.1551，最小值 0.0000，最大值 11.1856；其中 88/296 家公司的宽口径暴露度为 0

**与论文核对**：论文表 1（`data/processed/table_descriptive.csv` 中“AI暴露度-宽口径(每万字)”一行）为均值 0.4393、中位数 0.0979、标准差 1.1551、最小值 0.0000、最大值 11.1856。重算值与论文的差异在 2e-5 以内，属于四舍五入误差，**完全一致**。ChatGPT 事件样本（N = 296）的均值和中位数也相同。

**小数位口径**：论文描述性统计保留 4 位小数。

**最终答案：宽口径 AI 暴露度（每万字词频，未取对数）的均值为 0.4393，中位数为 0.0979。**

---

# 阶段：SYNTHESIZE（汇总）

### [53] 系统提示（synthesizer）

```text
你是实证研究项目的汇总者。根据各步骤的执行记录，给出最终答案。
要求：用简洁中文；必须逐项列出任务要求核对的关键数字，并说明是否与目标一致；
不要编造未在步骤记录中出现的数字。
```

## [54] 助手

**最终答案：宽口径 AI 暴露度（每万字词频，未取对数）的均值为 0.4393，中位数为 0.0979。**

任务要求核对：
- 均值：0.4393（论文表 1 口径，保留 4 位小数）——与目标一致
- 中位数：0.0979（论文表 1 口径，保留 4 位小数）——与目标一致
- 样本量：N = 296（回归样本，GPT-4 主事件）——与论文口径一致
- 变量口径：`ai_exposure_broad`，未取对数，每万字词频——与题目要求一致

说明：步骤 3 按 `prep()` 口径独立重算得均值 0.439280、中位数 0.097894，与论文表 1 及 `table_descriptive.csv` 一致（差异在四舍五入误差内）。

---

## 最终答案

**最终答案：宽口径 AI 暴露度（每万字词频，未取对数）的均值为 0.4393，中位数为 0.0979。**

任务要求核对：
- 均值：0.4393（论文表 1 口径，保留 4 位小数）——与目标一致
- 中位数：0.0979（论文表 1 口径，保留 4 位小数）——与目标一致
- 样本量：N = 296（回归样本，GPT-4 主事件）——与论文口径一致
- 变量口径：`ai_exposure_broad`，未取对数，每万字词频——与题目要求一致

说明：步骤 3 按 `prep()` 口径独立重算得均值 0.439280、中位数 0.097894，与论文表 1 及 `table_descriptive.csv` 一致（差异在四舍五入误差内）。
