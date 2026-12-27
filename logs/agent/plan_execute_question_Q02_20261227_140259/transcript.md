# Harness 对话记录：plan_execute / question_Q02

- 时间：2026-12-27T14:02:59
- harness：`plan_execute`
- task：`question_Q02`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

---

# 阶段：PLAN（规划）

### [3] 系统提示（planner）

```text
你是一名实证研究项目的规划者。请把用户的实证任务拆解为 4–8 个可执行步骤。
只输出一个 JSON 对象，格式：
{"steps": [{"title": "步骤标题", "goal": "这一步要做什么、用哪些文件、产出什么"}]}
要求：步骤按依赖顺序排列；第一步必须是查看工作区/数据结构；最后一步必须包含写出结果文件与核对关键数字。
```

## [4] 助手

{"steps": [{"title": "查看工作区与数据结构", "goal": "列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。"}, {"title": "定位论文中关于AI暴露度文本分析的描述", "goal": "在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。"}, {"title": "核对候选样本数据文件", "goal": "读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。"}, {"title": "核对年报解析结果数据", "goal": "读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。"}, {"title": "交叉验证与口径确认", "goal": "用代码或脚本复算候选样本数与解析成功数，与论文中报告的数字比对，确认小数位与统计口径（如是否剔除重复、是否按企业年度去重）。"}, {"title": "写出结果文件并核对关键数字", "goal": "将候选样本家数与年报解析成功家数写入结果文件（如JSON/CSV），并再次核对两个关键数字与论文口径一致后输出简洁答案。"}]}

---

# 阶段：EXECUTE 步骤 1/4：查看工作区与数据结构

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
问题：AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。
2. 定位论文中关于AI暴露度文本分析的描述 —— 在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。
3. 核对候选样本数据文件 —— 读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。
4. 核对年报解析结果数据 —— 读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。

已完成步骤的产出：
（无）

现在请执行【步骤 1】：查看工作区与数据结构
目标：列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。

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
FILE agent/questions/results/plan_execute.json  (1400 bytes)
FILE agent/questions/results/rag.json  (26390 bytes)
FILE agent/questions/results/rag_scored.json  (33343 bytes)
FILE agent/questions/results/react.json  (73028 bytes)
FILE agent/questions/results/react_scored.json  (80135 bytes)
FILE agent/questions/results/score_summary.md  (285 bytes)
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
FILE logs/agent/plan_execute_question_Q02_20261227_140259/run.log  (421 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/transcript.jsonl  (7440 bytes)
FILE logs/agent/plan_execute_question_Q02_20261227_140259/transcript.md  (5233 bytes)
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
{"path": "paper", "recursive": true}
```

- 工具调用 `list_files`：

```json
{"path": "results", "recursive": true}
```

### [15] 工具返回 `list_files`

```text
FILE paper/.DS_Store  (8196 bytes)
FILE paper/.gitkeep  (0 bytes)
DIR  paper/figures
FILE paper/figures/fig_ar_path_chatgpt.png  (151987 bytes)
FILE paper/figures/fig_ar_path_gpt4.png  (152217 bytes)
DIR  paper/references
FILE paper/references/Acemoglu_2022_AI_and_Jobs.pdf  (1775269 bytes)
FILE paper/references/Eloundou_2023_GPTs_are_GPTs.pdf  (1167781 bytes)
FILE paper/references/Felten_2023_ChatGPT_Occupations_Industries.pdf  (874167 bytes)
FILE paper/references/Peng_2023_AI_Developer_Productivity_Copilot.pdf  (1102334 bytes)
FILE paper/不一致原因分析.md  (7015 bytes)
FILE paper/研究设计.md  (4102 bytes)
FILE paper/论文.html  (29838 bytes)
FILE paper/论文.md  (19885 bytes)
```

### [16] 工具返回 `list_files`

```text
(空目录)
```

## [17] 助手

（无文本，发起工具调用）

- 工具调用 `grep_text`：

```json
{"pattern": "候选样本|解析成功|年报解析|AI 暴露度|文本分析", "path": "paper"}
```

- 工具调用 `read_file`：

```json
{"path": "code/03_ai_exposure.py"}
```

### [18] 工具返回 `grep_text`

```text
paper/不一致原因分析.md:21: - **修正**：在 `paper/研究设计.md`、任务书与论文表 5 注中写明「4 个安慰剂事件合并后统一确定行业分组，AI 暴露度在每个事件子样本内分别标准化」；重跑 ReAct，26/26 一致。
paper/研究设计.md:9: GPT-4 发布（2023-03-15）作为一次外生的技术冲击，AI 暴露度不同的 A 股上市公司市场反应是否不同？市场是将其视为"效率赋能"还是"替代威胁"？与 ChatGPT 首次发布（2022-11-30）相比，市场定价有何变化？
paper/研究设计.md:13: - **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
paper/研究设计.md:14: - **H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
paper/研究设计.md:15: - **H3（异质性）**：AI 暴露度的定价效应在不同行业属性与不同规模的公司中均存在。
paper/研究设计.md:23: | 年报文本 | 巨潮资讯（公开披露 PDF） | 构造 AI 暴露度指标 |
paper/研究设计.md:26: **AI 暴露度样本**：2021 年末流通市值前 300 的非金融 A 股；剔除年报缺失/解析失败后，回归样本 296 家。
paper/研究设计.md:46: - AIExposure：自建 AI 暴露度指标（年报中 AI 关键词词频 / 总字符 × 10000，取 ln(1+x) 后标准化）
paper/研究设计.md:58: 安慰剂检验口径：将 4 个安慰剂事件日的样本纵向合并后**统一**确定行业固定效应分组（在合并样本中观测数 ≥ 5 的行业单独设虚拟变量，其余归入"其他"）；AI 暴露度在每个事件子样本内分别做 z-score；其余设定与主回归一致（控制变量、HC1 稳健标准误）。
paper/研究设计.md:62: 1. 基于 2021 年年报文本**自建 AI 暴露度指标**（核心口径 + 宽口径），属于独特数据构造。
paper/研究设计.md:68: - GPT-4 事件主回归：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003，含控制变量与行业 FE，N=296）
paper/论文.html:42: <p><strong>摘要</strong>：本文以 2023 年 3 月 15 日 GPT-4 发布为外生冲击，利用 2021 年年报文本构造 A 股上市公司 AI 暴露度指标，采用事件研究法考察生成式 AI 冲击的横截面定价效应。在控制公司特征与行业固定效应后，AI 暴露度每提高一个标准差，[-5,5] 窗口累计异常收益提高约 2.15 个百分点，高暴露组 CAR 较低暴露组高 3.41 个百
paper/论文.html:43: <p><strong>关键词</strong>：生成式人工智能；GPT-4；事件研究；AI 暴露度；企业价值</p>
paper/论文.html:46: <p>现有研究多从劳动力市场角度评估 AI 的冲击。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）估计大语言模型可能影响美国约 80% 的劳动者；Peng et al.（2023）发现 G
paper/论文.html:47: <p>本文的边际贡献体现在三个方面。第一，在数据构造上，本文基于 2021 年年报文本自建 AI 暴露度指标，以关键词词频刻画企业在生成式 AI 冲击前的技术暴露程度，属于独特的数据构造。第二，在研究设计上，本文对比 ChatGPT 首次发布与 GPT-4 发布两次冲击，发现市场定价经历了从行业层面到企业层面的扩散：ChatGPT 发布时 AI 暴露度仅在行业层面有差异，加入行业固定效应后消失；而
paper/论文.html:51: <p>关于人工智能经济效应的研究主要沿两条线索展开。第一条线索关注 AI 对劳动力市场的影响。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度较高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）基于大语言模型能力评估认为，美国约 80% 的
paper/论文.html:55: <p>生成式 AI 对企业价值的影响存在两种竞争性解释。<strong>赋能假说</strong>认为，AI 暴露度高的企业能够更快地将大模型技术嵌入研发、生产、营销与管理流程，降低成本、提升效率，从而在冲击中获得更高的市场估值；<strong>替代假说</strong>认为，AI 暴露度高的企业其现有业务更容易被大模型替代，竞争壁垒被削弱，市场反应更负面。</p>
paper/论文.html:57: <p><strong>H1（赋能假说）</strong>：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。</p>
paper/论文.html:58: <p><strong>H2（首次冲击的行业层面定价）</strong>：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。</p>
paper/论文.html:59: <p><strong>H3（异质性）</strong>：AI 暴露度的定价效应在不同行业属性与不同规模的公司中均存在。</p>
paper/论文.html:63: <p>事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。</p>
paper/论文.html:64: <h3>（二）AI 暴露度指标构造</h3>
paper/论文.html:65: <p>本文使用 Python 的 <code>pypdf</code> 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：</p>
paper/论文.html:80: <p>表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。</p>
paper/论文.html:119: <td>AI 暴露度（核心口径）</td>
paper/论文.html:127: <td>AI 暴露度（宽口径）</td>
paper/论文.html:178: <p>表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272
paper/论文.html:194: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:210: <td>AI 暴露度（核心口径，z）</td>
paper/论文.html:261: <p>按宽口径 AI 暴露度中位数将样本分为高暴露组与低暴露组（各 148 家）。高暴露组 CAR[-5,5] 均值为 1.55%，低暴露组为 -1.87%，两组差异为 3.41 个百分点，Welch t 检验的 t 值为 4.11，p 值为 0.0001。图 1 描绘了事件窗口 [-10,10] 内两组平均异常收益的逐日路径：事件日之前两组走势接近，事件日之后第 2 日至第 8 日，高暴露组的平
paper/论文.html:264: <p>表 3 报告了 ChatGPT 发布事件（2022 年 11 月 30 日）的回归结果。列（1）加入行业固定效应后，AI 暴露度系数为 -0.0000（t=-0.01，p=0.991），完全不显著；列（2）不加行业固定效应时系数为 -0.0094（t=-3.01，p=0.003），显著为负；列（3）[-10,10] 窗口加入行业固定效应后仍不显著（p=0.808）。这一对比表明，ChatGP
paper/论文.html:277: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:316: <p>表 4 将样本按行业属性与规模分组。列（1）为科技相关行业（电子信息、电子器件、仪器仪表、传媒娱乐等，50 家），系数为 0.0167（p=0.021）；列（2）为非科技行业（246 家），系数为 0.0235（p=0.022）。列（3）与列（4）按规模中位数分组，大公司与小公司的系数分别为 0.0259（p=0.004）与 0.0282（p&lt;0.001）。结果表明，AI 暴露度的定价
paper/论文.html:330: <td>AI 暴露度（宽口径，z）</td>
paper/论文.html:369: <p>表 2 列（3）显示，在较短的 [-1,1] 窗口内，AI 暴露度系数为 0.0025（p=0.201），不显著；而在 [-5,5] 与 [-10,10] 窗口内系数分别增至 0.0215 与 0.0342，且均在 1% 水平上显著。这说明市场对 GPT-4 的反应并非在发布当日一步到位，而是在随后数日内逐步扩散与消化，与图 1 中第 2 日至第 8 日高暴露组持续跑赢的形态一致。</p>
paper/论文.html:373: <p>本文选取 2022 年 6 月 15 日、8 月 17 日、9 月 15 日与 10 月 19 日四个 ChatGPT 发布之前的交易日作为安慰剂事件日，重复主回归设定。表 5 显示，四个安慰剂日期的 AI 暴露度系数均不显著（p 值分别为 0.169、0.102、0.943、0.950），且系数绝对值明显小于主回归，说明主结果并非由 AI 暴露度与收益率的固有相关性驱动。</p>
paper/论文.html:421: <p>注：4 个安慰剂事件样本合并后统一确定行业固定效应分组（观测数 ≥ 5 的行业单独设虚拟变量）；AI 暴露度在每个事件子样本内分别标准化。</p>
paper/论文.html:423: <p>本文结果支持"赋能假说"：GPT-4 发布后，市场在同一行业内给予 AI 暴露度更高的公司显著更高的异常收益。可能的解释是，GPT-4 展现出的通用推理与多模态能力使投资者相信，前期在 AI 领域有技术储备或应用布局的公司能够更快实现降本增效，从而提升企业价值。相比之下，ChatGPT 首次发布时，市场尚未形成对具体受益企业的清晰判断，反应更多体现在行业层面。</p>
paper/论文.html:424: <p>本文也存在以下局限：第一，AI 暴露度基于 2021 年年报文本词频构造，可能存在"言行不一"的度量噪声，未来可结合专利、招聘、研发投入等多维数据改进；第二，样本为 2021 年末流通市值前 300 的非金融公司，结论对中小市值公司的外推需谨慎；第三，事件研究识别的是短期市场反应，无法直接观测长期经营绩效；第四，事件日附近可能叠加其他宏观信息，本文通过行业固定效应、不同窗口与安慰剂检验缓解，
paper/论文.html:426: <p>本文利用 GPT-4 发布这一外生冲击，基于自建的 A 股上市公司 AI 暴露度指标，考察了生成式 AI 冲击的企业价值效应。主要结论如下：第一，GPT-4 发布后，AI 暴露度越高的公司累计异常收益显著更高，AI 暴露度每提高一个标准差，CAR[-5,5] 提高约 2.15 个百分点；第二，该效应在不同事件窗口、不同指标口径、不同行业与规模子样本中均稳健，且通过安慰剂检验；第三，ChatG
paper/论文.html:450: <td>AI 暴露度（核心口径）</td>
paper/论文.html:454: <td>AI 暴露度（宽口径）</td>
paper/论文.md:3: **摘要**：本文以 2023 年 3 月 15 日 GPT-4 发布为外生冲击，利用 2021 年年报文本构造 A 股上市公司 AI 暴露度指标，采用事件研究法考察生成式 AI 冲击的横截面定价效应。在控制公司特征与行业固定效应后，AI 暴露度每提高一个标准差，[-5,5] 窗口累计异常收益提高约 2.15 个百分点，高暴露组 CAR 较低暴露组高 3.41 个百分点；该效应在 [-10,10]
paper/论文.md:5: **关键词**：生成式人工智能；GPT-4；事件研究；AI 暴露度；企业价值
paper/论文.md:11: 现有研究多从劳动力市场角度评估 AI 的冲击。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）估计大语言模型可能影响美国约 80% 的劳动者；Peng et al.（2023）发现 GitH
paper/论文.md:13: 本文的边际贡献体现在三个方面。第一，在数据构造上，本文基于 2021 年年报文本自建 AI 暴露度指标，以关键词词频刻画企业在生成式 AI 冲击前的技术暴露程度，属于独特的数据构造。第二，在研究设计上，本文对比 ChatGPT 首次发布与 GPT-4 发布两次冲击，发现市场定价经历了从行业层面到企业层面的扩散：ChatGPT 发布时 AI 暴露度仅在行业层面有差异，加入行业固定效应后消失；而 GP
paper/论文.md:21: 关于人工智能经济效应的研究主要沿两条线索展开。第一条线索关注 AI 对劳动力市场的影响。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度较高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）基于大语言模型能力评估认为，美国约 80% 的劳动者
paper/论文.md:29: 生成式 AI 对企业价值的影响存在两种竞争性解释。**赋能假说**认为，AI 暴露度高的企业能够更快地将大模型技术嵌入研发、生产、营销与管理流程，降低成本、提升效率，从而在冲击中获得更高的市场估值；**替代假说**认为，AI 暴露度高的企业其现有业务更容易被大模型替代，竞争壁垒被削弱，市场反应更负面。
paper/论文.md:33: **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
paper/论文.md:35: **H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
paper/论文.md:37: **H3（异质性）**：AI 暴露度的定价效应在不同行业属性与不同规模的公司中均存在。
paper/论文.md:45: 事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。
paper/论文.md:47: ### （二）AI 暴露度指标构造
paper/论文.md:49: 本文使用 Python 的 `pypdf` 库提取 2021 年年度报告全文，统计 AI 相关关键词出现次数，并以每万字词频度量 AI 暴露度：
paper/论文.md:73: 表 1 报告了 GPT-4 事件样本的描述性统计。样本公司 CAR[-5,5] 均值为 -0.16%，标准差为 7.33%；宽口径 AI 暴露度均值为 0.4393（每万字），中位数为 0.0979，最大值为 11.19；核心口径均值为 0.1225，中位数为 0，说明超过半数公司在 2021 年年报中未提及核心 AI 术语。公司规模均值为 24.93，Beta 均值为 0.94。
paper/论文.md:82: | AI 暴露度（核心口径） | 0.1225 | 0.4674 | 0.0000 | 0.0000 | 6.8731 |
paper/论文.md:83: | AI 暴露度（宽口径） | 0.4393 | 1.1551 | 0.0000 | 0.0979 | 11.1856 |
paper/论文.md:94: 表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272（t=
paper/论文.md:102: | AI 暴露度（宽口径，z） | 0.0215*** | 0.0272*** | 0.0025 | 0.0342*** | |
paper/论文.md:104: | AI 暴露度（核心口径，z） | | | | | 0.0232** |
...[更多命中已省略]
```

### [19] 工具返回 `read_file`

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

## [20] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import pandas as pd\ndf = pd.read_csv('data/processed/ai_exposure.csv')\nprint(df.shape)\nprint(list(df.columns))\nprint(df['status'].value_counts(dropna=False))\nprint(df['symbol'].nunique(), df['code'].nunique())\nprint(df.head(3).to_string())\n"}
```

### [21] 工具返回 `run_python`

```text
[exit=0]
(300, 26)
['symbol', 'code', 'name', 'status', 'ann_title', 'ann_date', 'pages', 'total_chars', 'ai_core_count', 'ai_broad_count', 'ai_exposure', 'ai_exposure_broad', 'kw_人工智能', 'kw_大模型', 'kw_大语言模型', 'kw_机器学习', 'kw_深度学习', 'kw_神经网络', 'kw_自然语言处理', 'kw_计算机视觉', 'kw_语音识别', 'kw_知识图谱', 'kw_生成式', 'kw_AIGC', 'kw_ChatGPT', 'kw_预训练模型']
status
ok                                297
no_report                           2
parse_failed:LimitReachedError      1
Name: count, dtype: int64
300 300
     symbol    code   name status               ann_title    ann_date  pages  total_chars  ai_core_count  ai_broad_count  ai_exposure  ai_exposure_broad  kw_人工智能  kw_大模型  kw_大语言模型  kw_机器学习  kw_深度学习  kw_神经网络  kw_自然语言处理  kw_计算机视觉  kw_语音识别  kw_知识图谱  kw_生成式  kw_AIGC  kw_ChatGPT  kw_预训练模型
0  sz000858     858  五 粮 液     ok               2021年年度报告  2022-04-29  156.0     178995.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
1  sh601857  601857   中国石油     ok  中国石油天然气股份有限公司2021 年度报告  2022-04-01  282.0     266128.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
2  sh600519  600519   贵州茅台     ok           贵州茅台2021年年度报告  2022-03-31  124.0     150897.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
```

## [22] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import pandas as pd\ndf = pd.read_csv('data/processed/ai_exposure.csv')\nprint(df[df['status']!='ok'][['symbol','code','name','status','ann_title','ann_date']].to_string())\nprint('---step3 sample screen---')\nprint(open('data/processed/step3_sample_screen.csv').read())\n"}
```

### [23] 工具返回 `run_python`

```text
[exit=0]
       symbol    code  name                          status  ann_title    ann_date
184  sh600754  600754  锦江酒店                       no_report        NaN         NaN
210  sh603816  603816  顾家家居                       no_report        NaN         NaN
253  sz300363  300363  博腾股份  parse_failed:LimitReachedError  2021年年度报告  2022-03-26
---step3 sample screen---
﻿step,n,note
0. event_study_gpt4.csv 原始行数,3677,列数=20
1. car_m5p5 非缺失,3673,
2. ai_exposure.csv 原始行数,300,"status 分布={'ok': 297, 'no_report': 2, 'parse_failed:LimitReachedError': 1}"
3. ai_exposure status=='ok',297,
4. industry_map.csv 行数,2976,
5. 事件样本 ∩ ai_exposure(ok) 内连接,297,
6. 左连接 industry_map,297,行业缺失=55
7. dropna(controls + ai_z + ai_broad_z),296,
8. 行业 FE 分组后（>=5 单独，其余'其他'）,296,"独立行业组数=21, 其他组观测=40"
"9. 主回归最终样本（dep=car_m5p5, key=ai_broad_z）",296,
10. 设计矩阵列数（key+5控制+行业虚拟+常数）,28,行业虚拟变量数=21
```

## [24] 助手

**步骤 1 完成：工作区与数据结构已定位**

**目录结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`（AI 暴露度文本分析结果）、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`step3_sample_screen.csv`、`regression_results.csv`、`table_descriptive.csv` 等
- `code/`：`00_fetch_industry.py`、`01_fetch_stock_data.py`、`02_event_study.py`、`03_ai_exposure.py`（年报下载+解析+词频统计）、`04_regression.py`、`05_descriptive_and_figures.py`、`step3_sample_screen.py`
- `agent/`、`logs/`：harness 代码与运行记录

**关键文件与字段**
- `data/processed/ai_exposure.csv`：300 行 × 26 列，字段含 `symbol, code, name, status, ann_title, ann_date, pages, total_chars, ai_core_count, ai_broad_count, ai_exposure, ai_exposure_broad` 及 14 个核心关键词词频列。`status` 分布：`ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363）。
- `code/03_ai_exposure.py`：`TOP_N = 300`，样本为 2021 年末流通市值前 300 的非金融 A 股（剔除金融行业与名称含银行/证券/保险等关键词），用 pypdf 解析 2021 年年报 PDF。
- `data/processed/step3_sample_screen.csv`：记录筛选链条——ai_exposure 原始 300 行 → status=='ok' 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回归样本 296。

**论文口径表述**（`paper/论文.md` 第 45 行）："选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。"

即：候选样本 300 家，年报解析成功 297 家（3 家失败：2 家未找到年报、1 家解析失败）。

---

# 阶段：EXECUTE 步骤 2/4：定位论文中关于AI暴露度文本分析的描述

### [27] 系统提示（executor step 2）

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

## [28] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。
2. 定位论文中关于AI暴露度文本分析的描述 —— 在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。
3. 核对候选样本数据文件 —— 读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。
4. 核对年报解析结果数据 —— 读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。

已完成步骤的产出：
[步骤 1] 产出：
**步骤 1 完成：工作区与数据结构已定位**

**目录结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`（AI 暴露度文本分析结果）、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`step3_sample_screen.csv`、`regression_results.csv`、`table_descriptive.csv` 等
- `code/`：`00_fetch_industry.py`、`01_fetch_stock_data.py`、`02_event_study.py`、`03_ai_exposure.py`（年报下载+解析+词频统计）、`04_regression.py`、`05_descriptive_and_figures.py`、`step3_sample_screen.py`
- `agent/`、`logs/`：harness 代码与运行记录

**关键文件与字段**
- `data/processed/ai_exposure.csv`：300 行 × 26 列，字段含 `symbol, code, name, status, ann_title, ann_date, pages, total_chars, ai_core_count, ai_broad_count, ai_exposure, ai_exposure_broad` 及 14 个核心关键词词频列。`status` 分布：`ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363）。
- `code/03_ai_exposure.py`：`TOP_N = 300`，样本为 2021 年末流通市值前 300 的非金融 A 股（剔除金融行业与名称含银行/证券/保险等关键词），用 pypdf 解析 2021 年年报 PDF。
- `data/processed/step3_sample_screen.csv`：记录筛选链条——ai_exposure 原始 300 行 → status=='ok' 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回

现在请执行【步骤 2】：定位论文中关于AI暴露度文本分析的描述
目标：在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。

## [29] 助手

我会在论文文件中检索相关关键词。

- 工具调用 `grep_text`：

```json
{"pattern": "AI暴露度|文本分析|候选样本|年报解析|解析成功|300家|297", "path": "paper"}
```

- 工具调用 `list_files`：

```json
{"path": "paper"}
```

### [30] 工具返回 `grep_text`

```text
paper/不一致原因分析.md:26: - **定位**：297 家 AI 样本中有 55 家在 `industry_map.csv` 中无行业记录。基准脚本把缺失填为「未知」，因观测数 55 ≥ 5，「未知」单独成为一组虚拟变量；Plan-Execute 把缺失并入「其他」，与其余小行业混成一组，设计矩阵不同，故系数与 R² 偏移。
paper/论文.html:63: <p>事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。</p>
paper/论文.md:45: 事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。
```

### [31] 工具返回 `list_files`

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

## [32] 助手

（无文本，发起工具调用）

- 工具调用 `grep_text`：

```json
{"pattern": "年报|样本|暴露", "path": "paper/研究设计.md"}
```

- 工具调用 `read_file`：

```json
{"path": "paper/论文.md", "start_line": 35, "max_lines": 30}
```

### [33] 工具返回 `grep_text`

```text
paper/研究设计.md:9: GPT-4 发布（2023-03-15）作为一次外生的技术冲击，AI 暴露度不同的 A 股上市公司市场反应是否不同？市场是将其视为"效率赋能"还是"替代威胁"？与 ChatGPT 首次发布（2022-11-30）相比，市场定价有何变化？
paper/研究设计.md:13: - **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
paper/研究设计.md:14: - **H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
paper/研究设计.md:15: - **H3（异质性）**：AI 暴露度的定价效应在不同行业属性与不同规模的公司中均存在。
paper/研究设计.md:23: | 年报文本 | 巨潮资讯（公开披露 PDF） | 构造 AI 暴露度指标 |
paper/研究设计.md:25: **事件研究样本**：2021-09-01 前上市、剔除 ST 与金融行业的 A 股 3678 只，其中 3669 只有效计算 CAR。
paper/研究设计.md:26: **AI 暴露度样本**：2021 年末流通市值前 300 的非金融 A 股；剔除年报缺失/解析失败后，回归样本 296 家。
paper/研究设计.md:46: - AIExposure：自建 AI 暴露度指标（年报中 AI 关键词词频 / 总字符 × 10000，取 ln(1+x) 后标准化）
paper/研究设计.md:48: - δ_j：行业固定效应（在回归样本中观测数 ≥ 5 的行业单独设虚拟变量，其余归入"其他"；未匹配到行业分类的公司记为"未知"，与其他行业一样参与 ≥ 5 的判定）
paper/研究设计.md:53: - 更换暴露度口径（核心口径 vs 宽口径）
paper/研究设计.md:58: 安慰剂检验口径：将 4 个安慰剂事件日的样本纵向合并后**统一**确定行业固定效应分组（在合并样本中观测数 ≥ 5 的行业单独设虚拟变量，其余归入"其他"）；AI 暴露度在每个事件子样本内分别做 z-score；其余设定与主回归一致（控制变量、HC1 稳健标准误）。
paper/研究设计.md:62: 1. 基于 2021 年年报文本**自建 AI 暴露度指标**（核心口径 + 宽口径），属于独特数据构造。
paper/研究设计.md:68: - GPT-4 事件主回归：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003，含控制变量与行业 FE，N=296）
paper/研究设计.md:69: - 高暴露组 CAR[-5,5] 1.55%，低暴露组 -1.87%，差异 3.41 个百分点（t=4.11，p=0.0001）
```

### [34] 工具返回 `read_file`

```text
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
...[还有 144 行]
```

## [35] 助手

（无文本，发起工具调用）

- 工具调用 `grep_text`：

```json
{"pattern": "300|296|297|解析|缺失", "path": "paper/论文.md"}
```

### [36] 工具返回 `grep_text`

```text
paper/论文.md:43: 本文以 A 股上市公司为研究对象，数据来源如下：（1）个股日行情（后复权收盘价、成交额、换手率）与沪深 300 指数日行情来自公开行情接口；（2）行业分类来自公开行业分类数据；（3）年报文本来自巨潮资讯网公开披露的 2021 年年度报告 PDF。
paper/论文.md:45: 事件研究样本为 2021 年 9 月 1 日前上市、剔除 ST 与金融行业后的 3678 只 A 股，其中 3669 只在事件窗口内具有有效 CAR。AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。
paper/论文.md:59: **异常收益计算**：以沪深 300 指数收益率为市场收益，采用市场模型估计正常收益：
paper/论文.md:63: 估计窗口为事件日前 [-250, -30] 个交易日，要求至少 120 个有效观测。异常收益 $AR_{it} = R_{it} - (\hat\alpha_i + \hat\beta_i R_{mt})$，累计异常收益 $CAR_i = \sum_{t} AR_{it}$，事件窗口分别为 [-1,1]、[-5,5] 与 [-10,10]。若个股在窗口内因停牌缺少交易日，有效交易日不少于窗口长度约
paper/论文.md:75: **表 1 描述性统计（N = 296）**
paper/论文.md:108: | N | 296 | 296 | 296 | 296 | 296 |
paper/论文.md:172: | 2022-09-15 | -0.0003 | 0.0036 | -0.07 | 0.943 | 296 |
paper/论文.md:173: | 2022-10-19 | -0.0004 | 0.0063 | -0.06 | 0.950 | 296 |
paper/论文.md:181: 本文也存在以下局限：第一，AI 暴露度基于 2021 年年报文本词频构造，可能存在"言行不一"的度量噪声，未来可结合专利、招聘、研发投入等多维数据改进；第二，样本为 2021 年末流通市值前 300 的非金融公司，结论对中小市值公司的外推需谨慎；第三，事件研究识别的是短期市场反应，无法直接观测长期经营绩效；第四，事件日附近可能叠加其他宏观信息，本文通过行业固定效应、不同窗口与安慰剂检验缓解，但仍无
```

## [37] 助手

**步骤 2 完成：论文口径已定位**

**论文表述位置**
- `paper/论文.md` 第 45 行（对应 `paper/论文.html` 第 63 行），位于「三、研究设计 →（一）样本与数据」：
  > “AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。”
- `paper/研究设计.md` 第 26 行（样本口径汇总表）：
  > “**AI 暴露度样本**：2021 年末流通市值前 300 的非金融 A 股；剔除年报缺失/解析失败后，回归样本 296 家。”
- 相关佐证：`paper/论文.md` 第 75 行「表 1 描述性统计（N = 296）」、第 108 行回归表 N 均为 296；第 181 行局限部分重申“样本为 2021 年末流通市值前 300 的非金融公司”。

**论文口径要点**
1. **候选样本（文本分析样本）= 300 家**：2021 年末流通市值排名前 300 的非金融 A 股（剔除金融行业）。
2. **解析成功家数**：论文**未直接给出“解析成功家数”这一数字**，只给出“剔除年报缺失或解析失败样本后，与财务控制变量匹配的回归样本为 296 家”。即论文口径下 300 → 296（减少 4 家），但该 296 是“剔除年报缺失/解析失败 + 与财务控制变量匹配”后的最终回归样本，并非纯粹的解析成功家数。
3. 论文未在正文/附录中披露解析失败的具体公司名单或失败原因（如 `no_report`、`parse_failed`），也未出现“297”这一数字（297 仅见于 `paper/不一致原因分析.md` 第 26 行，指 `status=='ok'` 的 AI 样本家数，用于解释行业缺失分组差异）。

**与数据文件的潜在口径差异（供后续步骤核对）**：`data/processed/ai_exposure.csv` 中 `status=='ok'` 为 297 家（2 家 `no_report`、1 家 `parse_failed`），与论文“300 → 296”的表述存在 1 家差异，需在步骤 3/4 中核对（可能源于控制变量匹配再剔除 1 家）。

---

# 阶段：EXECUTE 步骤 3/4：核对候选样本数据文件

### [40] 系统提示（executor step 3）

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

## [41] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。
2. 定位论文中关于AI暴露度文本分析的描述 —— 在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。
3. 核对候选样本数据文件 —— 读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。
4. 核对年报解析结果数据 —— 读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。

已完成步骤的产出：
[步骤 1] 产出：
**步骤 1 完成：工作区与数据结构已定位**

**目录结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`（AI 暴露度文本分析结果）、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`step3_sample_screen.csv`、`regression_results.csv`、`table_descriptive.csv` 等
- `code/`：`00_fetch_industry.py`、`01_fetch_stock_data.py`、`02_event_study.py`、`03_ai_exposure.py`（年报下载+解析+词频统计）、`04_regression.py`、`05_descriptive_and_figures.py`、`step3_sample_screen.py`
- `agent/`、`logs/`：harness 代码与运行记录

**关键文件与字段**
- `data/processed/ai_exposure.csv`：300 行 × 26 列，字段含 `symbol, code, name, status, ann_title, ann_date, pages, total_chars, ai_core_count, ai_broad_count, ai_exposure, ai_exposure_broad` 及 14 个核心关键词词频列。`status` 分布：`ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363）。
- `code/03_ai_exposure.py`：`TOP_N = 300`，样本为 2021 年末流通市值前 300 的非金融 A 股（剔除金融行业与名称含银行/证券/保险等关键词），用 pypdf 解析 2021 年年报 PDF。
- `data/processed/step3_sample_screen.csv`：记录筛选链条——ai_exposure 原始 300 行 → status=='ok' 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回

[步骤 2] 产出：
**步骤 2 完成：论文口径已定位**

**论文表述位置**
- `paper/论文.md` 第 45 行（对应 `paper/论文.html` 第 63 行），位于「三、研究设计 →（一）样本与数据」：
  > “AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。”
- `paper/研究设计.md` 第 26 行（样本口径汇总表）：
  > “**AI 暴露度样本**：2021 年末流通市值前 300 的非金融 A 股；剔除年报缺失/解析失败后，回归样本 296 家。”
- 相关佐证：`paper/论文.md` 第 75 行「表 1 描述性统计（N = 296）」、第 108 行回归表 N 均为 296；第 181 行局限部分重申“样本为 2021 年末流通市值前 300 的非金融公司”。

**论文口径要点**
1. **候选样本（文本分析样本）= 300 家**：2021 年末流通市值排名前 300 的非金融 A 股（剔除金融行业）。
2. **解析成功家数**：论文**未直接给出“解析成功家数”这一数字**，只给出“剔除年报缺失或解析失败样本后，与财务控制变量匹配的回归样本为 296 家”。即论文口径下 300 → 296（减少 4 家），但该 296 是“剔除年报缺失/解析失败 + 与财务控制变量匹配”后的最终回归样本，并非纯粹的解析成功家数。
3. 论文未在正文/附录中披露解析失败的具体公司名单或失败原因（如 `no_report`、`parse_failed`），也未出现“297”这一数字（297 仅见于 `paper/不一致原因分析.md` 第 26 行，指 `status=='ok'` 的 AI 样本家数，用于解释行业缺失分组差异）。

**与数据文件的潜在口径差异（供后续步骤核对）**：`data/processed/ai_exposure.csv` 中 `status=='ok'` 为 297 家（2 家 `no_report`、1 家 `parse_failed`），与论文“300 → 296”的表述存在 1 家差异，需在步骤 3/4 中核对（可能源于控制变量匹配再剔除 1 家）。

现在请执行【步骤 3】：核对候选样本数据文件
目标：读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。

## [42] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "import pandas as pd\ndf = pd.read_csv('data/processed/ai_exposure.csv')\nprint(df.shape)\nprint(df.columns.tolist())\nprint('rows', len(df))\nprint('unique symbol', df['symbol'].nunique())\nprint('unique code', df['code'].nunique())\nprint('unique name', df['name'].nunique())\nprint(df['status'].value_counts(dropna=False))\nprint(df['symbol'].duplicated().sum())\nprint(df.head(3).to_string())\n"}
```

- 工具调用 `run_python`：

```json
{"code": "import pandas as pd\ns = pd.read_csv('data/processed/step3_sample_screen.csv')\nprint(s.shape); print(s.columns.tolist()); print(s.to_string()[:3000])\n"}
```

### [43] 工具返回 `run_python`

```text
[exit=0]
(300, 26)
['symbol', 'code', 'name', 'status', 'ann_title', 'ann_date', 'pages', 'total_chars', 'ai_core_count', 'ai_broad_count', 'ai_exposure', 'ai_exposure_broad', 'kw_人工智能', 'kw_大模型', 'kw_大语言模型', 'kw_机器学习', 'kw_深度学习', 'kw_神经网络', 'kw_自然语言处理', 'kw_计算机视觉', 'kw_语音识别', 'kw_知识图谱', 'kw_生成式', 'kw_AIGC', 'kw_ChatGPT', 'kw_预训练模型']
rows 300
unique symbol 300
unique code 300
unique name 300
status
ok                                297
no_report                           2
parse_failed:LimitReachedError      1
Name: count, dtype: int64
0
     symbol    code   name status               ann_title    ann_date  pages  total_chars  ai_core_count  ai_broad_count  ai_exposure  ai_exposure_broad  kw_人工智能  kw_大模型  kw_大语言模型  kw_机器学习  kw_深度学习  kw_神经网络  kw_自然语言处理  kw_计算机视觉  kw_语音识别  kw_知识图谱  kw_生成式  kw_AIGC  kw_ChatGPT  kw_预训练模型
0  sz000858     858  五 粮 液     ok               2021年年度报告  2022-04-29  156.0     178995.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
1  sh601857  601857   中国石油     ok  中国石油天然气股份有限公司2021 年度报告  2022-04-01  282.0     266128.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
2  sh600519  600519   贵州茅台     ok           贵州茅台2021年年度报告  2022-03-31  124.0     150897.0            0.0             0.0          0.0                0.0      0.0     0.0       0.0      0.0      0.0      0.0        0.0       0.0      0.0      0.0     0.0      0.0         0.0       0.0
```

### [44] 工具返回 `run_python`

```text
[exit=0]
(11, 3)
['step', 'n', 'note']
                                        step     n                                                                        note
0               0. event_study_gpt4.csv 原始行数  3677                                                                       列数=20
1                            1. car_m5p5 非缺失  3673                                                                         NaN
2                    2. ai_exposure.csv 原始行数   300  status 分布={'ok': 297, 'no_report': 2, 'parse_failed:LimitReachedError': 1}
3                3. ai_exposure status=='ok'   297                                                                         NaN
4                     4. industry_map.csv 行数  2976                                                                         NaN
5              5. 事件样本 ∩ ai_exposure(ok) 内连接   297                                                                         NaN
6                        6. 左连接 industry_map   297                                                                     行业缺失=55
7    7. dropna(controls + ai_z + ai_broad_z)   296                                                                         NaN
8                8. 行业 FE 分组后（>=5 单独，其余'其他'）   296                                                         独立行业组数=21, 其他组观测=40
9   9. 主回归最终样本（dep=car_m5p5, key=ai_broad_z）   296                                                                         NaN
10               10. 设计矩阵列数（key+5控制+行业虚拟+常数）    28                                                                  行业虚拟变量数=21
```

## [45] 助手

**步骤 3 完成：候选样本清单已核对**

- 文件：`data/processed/ai_exposure.csv`，共 **300 行**；`symbol`、`code`、`name` 去重后均为 **300**，无重复记录。
- 与论文口径一致：论文（`paper/论文.md` 第 45 行、`paper/研究设计.md` 第 26 行）称“选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本”，即候选样本 **300 家**。
- 状态分布：`ok` 297、`no_report` 2（sh600754 锦江酒店、sh603816 顾家家居）、`parse_failed:LimitReachedError` 1（sz300363 博腾股份）。
- 筛选链条（`step3_sample_screen.csv`）：300 → `status=='ok'` 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回归样本 **296**，与论文“300 → 296”表述吻合（解析成功 297 家，其中 1 家因控制变量缺失再剔除）。

---

# 阶段：EXECUTE 步骤 4/4：核对年报解析结果数据

### [48] 系统提示（executor step 4）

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

## [49] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看工作区与数据结构 —— 列出仓库目录结构，定位论文正文、数据文件（如样本清单、年报解析结果、AI 暴露度文本分析结果）与相关代码脚本，确认各文件格式与字段含义。
2. 定位论文中关于AI暴露度文本分析的描述 —— 在论文正文/附录中检索“AI暴露度”“文本分析”“候选样本”“年报解析”等关键词，记录论文对候选样本量与解析成功家数的口径定义与表述位置。
3. 核对候选样本数据文件 —— 读取AI暴露度文本分析所用的候选样本清单文件，统计样本企业数量（去重后家数），确认与论文口径一致。
4. 核对年报解析结果数据 —— 读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。

已完成步骤的产出：
[步骤 1] 产出：
**步骤 1 完成：工作区与数据结构已定位**

**目录结构**
- `paper/`：论文正文 `论文.md`、`论文.html`、`研究设计.md`、`不一致原因分析.md`、`figures/`、`references/`
- `data/raw/`：`stock_daily.csv.gz`、`stock_list.csv`、`industry_map.csv`、`index_000300.csv`
- `data/processed/`：`ai_exposure.csv`（AI 暴露度文本分析结果）、`event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`、`step3_sample_screen.csv`、`regression_results.csv`、`table_descriptive.csv` 等
- `code/`：`00_fetch_industry.py`、`01_fetch_stock_data.py`、`02_event_study.py`、`03_ai_exposure.py`（年报下载+解析+词频统计）、`04_regression.py`、`05_descriptive_and_figures.py`、`step3_sample_screen.py`
- `agent/`、`logs/`：harness 代码与运行记录

**关键文件与字段**
- `data/processed/ai_exposure.csv`：300 行 × 26 列，字段含 `symbol, code, name, status, ann_title, ann_date, pages, total_chars, ai_core_count, ai_broad_count, ai_exposure, ai_exposure_broad` 及 14 个核心关键词词频列。`status` 分布：`ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363）。
- `code/03_ai_exposure.py`：`TOP_N = 300`，样本为 2021 年末流通市值前 300 的非金融 A 股（剔除金融行业与名称含银行/证券/保险等关键词），用 pypdf 解析 2021 年年报 PDF。
- `data/processed/step3_sample_screen.csv`：记录筛选链条——ai_exposure 原始 300 行 → status=='ok' 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回

[步骤 2] 产出：
**步骤 2 完成：论文口径已定位**

**论文表述位置**
- `paper/论文.md` 第 45 行（对应 `paper/论文.html` 第 63 行），位于「三、研究设计 →（一）样本与数据」：
  > “AI 暴露度指标需要逐份解析年报，本文选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本；剔除年报缺失或解析失败样本后，最终与财务控制变量匹配的回归样本为 296 家公司。”
- `paper/研究设计.md` 第 26 行（样本口径汇总表）：
  > “**AI 暴露度样本**：2021 年末流通市值前 300 的非金融 A 股；剔除年报缺失/解析失败后，回归样本 296 家。”
- 相关佐证：`paper/论文.md` 第 75 行「表 1 描述性统计（N = 296）」、第 108 行回归表 N 均为 296；第 181 行局限部分重申“样本为 2021 年末流通市值前 300 的非金融公司”。

**论文口径要点**
1. **候选样本（文本分析样本）= 300 家**：2021 年末流通市值排名前 300 的非金融 A 股（剔除金融行业）。
2. **解析成功家数**：论文**未直接给出“解析成功家数”这一数字**，只给出“剔除年报缺失或解析失败样本后，与财务控制变量匹配的回归样本为 296 家”。即论文口径下 300 → 296（减少 4 家），但该 296 是“剔除年报缺失/解析失败 + 与财务控制变量匹配”后的最终回归样本，并非纯粹的解析成功家数。
3. 论文未在正文/附录中披露解析失败的具体公司名单或失败原因（如 `no_report`、`parse_failed`），也未出现“297”这一数字（297 仅见于 `paper/不一致原因分析.md` 第 26 行，指 `status=='ok'` 的 AI 样本家数，用于解释行业缺失分组差异）。

**与数据文件的潜在口径差异（供后续步骤核对）**：`data/processed/ai_exposure.csv` 中 `status=='ok'` 为 297 家（2 家 `no_report`、1 家 `parse_failed`），与论文“300 → 296”的表述存在 1 家差异，需在步骤 3/4 中核对（可能源于控制变量匹配再剔除 1 家）。

[步骤 3] 产出：
**步骤 3 完成：候选样本清单已核对**

- 文件：`data/processed/ai_exposure.csv`，共 **300 行**；`symbol`、`code`、`name` 去重后均为 **300**，无重复记录。
- 与论文口径一致：论文（`paper/论文.md` 第 45 行、`paper/研究设计.md` 第 26 行）称“选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本”，即候选样本 **300 家**。
- 状态分布：`ok` 297、`no_report` 2（sh600754 锦江酒店、sh603816 顾家家居）、`parse_failed:LimitReachedError` 1（sz300363 博腾股份）。
- 筛选链条（`step3_sample_screen.csv`）：300 → `status=='ok'` 297 → 与事件样本内连接 297 → 剔除控制变量缺失后主回归样本 **296**，与论文“300 → 296”表述吻合（解析成功 297 家，其中 1 家因控制变量缺失再剔除）。

现在请执行【步骤 4】：核对年报解析结果数据
目标：读取年报解析结果/状态字段文件，统计解析成功（如状态标记为成功或文本非空）的企业家数，并检查失败或缺失记录。

## [50] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport pandas as pd\ndf = pd.read_csv('data/processed/ai_exposure.csv')\nprint(df.shape)\nprint(df['status'].value_counts(dropna=False))\nok = df[df['status']=='ok']\nprint('ok rows', len(ok))\nprint('total_chars null in ok:', ok['total_chars'].isna().sum())\nprint('total_chars<=0 in ok:', (ok['total_chars']<=0).sum())\nprint('pages null in ok:', ok['pages'].isna().sum())\nprint('ai_exposure null in ok:', ok['ai_exposure'].isna().sum())\nprint('ai_exposure_broad null in ok:', ok['ai_exposure_broad'].isna().sum())\nprint('ann_title null in ok:', ok['ann_title'].isna().sum())\nprint('ann_date null in ok:', ok['ann_date'].isna().sum())\nprint('unique symbols ok:', ok['symbol'].nunique())\nprint('--- non-ok records ---')\nprint(df[df['status']!='ok'][['symbol','code','name','status','ann_title','ann_date','pages','total_chars','ai_exposure']].to_string())\nprint('--- ok but text empty ---')\nprint(ok[ok['total_chars'].isna() | (ok['total_chars']<=0)][['symbol','name','status','total_chars']].to_string())\nprint('--- ok but ai_exposure null ---')\nprint(ok[ok['ai_exposure'].isna()][['symbol','name','status','total_chars','ai_exposure']].to_string())\nprint('--- summary stats ---')\nprint(ok[['pages','total_chars','ai_core_count','ai_broad_count','ai_exposure','ai_exposure_broad']].describe().to_string())\n"}
```

### [51] 工具返回 `run_python`

```text
[exit=0]
(300, 26)
status
ok                                297
no_report                           2
parse_failed:LimitReachedError      1
Name: count, dtype: int64
ok rows 297
total_chars null in ok: 0
total_chars<=0 in ok: 1
pages null in ok: 0
ai_exposure null in ok: 1
ai_exposure_broad null in ok: 1
ann_title null in ok: 0
ann_date null in ok: 0
unique symbols ok: 297
--- non-ok records ---
       symbol    code  name                          status  ann_title    ann_date  pages  total_chars  ai_exposure
184  sh600754  600754  锦江酒店                       no_report        NaN         NaN    NaN          NaN          NaN
210  sh603816  603816  顾家家居                       no_report        NaN         NaN    NaN          NaN          NaN
253  sz300363  300363  博腾股份  parse_failed:LimitReachedError  2021年年度报告  2022-03-26    NaN          NaN          NaN
--- ok but text empty ---
       symbol   name status  total_chars
119  sz000100  TCL科技     ok          0.0
--- ok but ai_exposure null ---
       symbol   name status  total_chars  ai_exposure
119  sz000100  TCL科技     ok          0.0          NaN
--- summary stats ---
            pages    total_chars  ai_core_count  ai_broad_count  ai_exposure  ai_exposure_broad
count  297.000000     297.000000     297.000000      297.000000   296.000000         296.000000
mean   250.734007  256104.202020       3.117845       11.316498     0.122486           0.439280
std     60.790068   75439.135849      13.197675       33.587031     0.467377           1.155081
min     26.000000       0.000000       0.000000        0.000000     0.000000           0.000000
25%    210.000000  208233.000000       0.000000        0.000000     0.000000           0.000000
50%    242.000000  245338.000000       0.000000        2.000000     0.000000           0.097894
75%    278.000000  286981.000000       2.000000       11.000000     0.092564           0.436754
max    516.000000  574736.000000     204.000000      338.000000     6.873084          11.185607
```

## [52] 助手

（无文本，发起工具调用）

- 工具调用 `run_python`：

```json
{"code": "\nimport pandas as pd\ndf = pd.read_csv('data/processed/ai_exposure.csv')\nok = df[df['status']=='ok']\nvalid = ok[ok['total_chars']>0]\nprint('ok & total_chars>0:', len(valid), 'unique', valid['symbol'].nunique())\nprint('ai_exposure non-null:', df['ai_exposure'].notna().sum())\nprint('ai_exposure_broad non-null:', df['ai_exposure_broad'].notna().sum())\n# check step3 screen\ns = pd.read_csv('data/processed/step3_sample_screen.csv')\nprint(s.to_string())\n"}
```

### [53] 工具返回 `run_python`

```text
[exit=0]
ok & total_chars>0: 296 unique 296
ai_exposure non-null: 296
ai_exposure_broad non-null: 296
                                        step     n                                                                        note
0               0. event_study_gpt4.csv 原始行数  3677                                                                       列数=20
1                            1. car_m5p5 非缺失  3673                                                                         NaN
2                    2. ai_exposure.csv 原始行数   300  status 分布={'ok': 297, 'no_report': 2, 'parse_failed:LimitReachedError': 1}
3                3. ai_exposure status=='ok'   297                                                                         NaN
4                     4. industry_map.csv 行数  2976                                                                         NaN
5              5. 事件样本 ∩ ai_exposure(ok) 内连接   297                                                                         NaN
6                        6. 左连接 industry_map   297                                                                     行业缺失=55
7    7. dropna(controls + ai_z + ai_broad_z)   296                                                                         NaN
8                8. 行业 FE 分组后（>=5 单独，其余'其他'）   296                                                         独立行业组数=21, 其他组观测=40
9   9. 主回归最终样本（dep=car_m5p5, key=ai_broad_z）   296                                                                         NaN
10               10. 设计矩阵列数（key+5控制+行业虚拟+常数）    28                                                                  行业虚拟变量数=21
```

## [54] 助手

**步骤 4 完成：年报解析结果已核对**

**文件**：`data/processed/ai_exposure.csv`（300 行）

**状态字段 `status` 分布**
- `ok`：**297** 家
- `no_report`：2 家（sh600754 锦江酒店、sh603816 顾家家居，无年报标题/日期/页数）
- `parse_failed:LimitReachedError`：1 家（sz300363 博腾股份，有年报标题与日期 2022-03-26，但解析中断，pages/total_chars 为空）

**解析成功口径核对**
- `status=='ok'` 且 `total_chars>0`（文本非空）：**296** 家（去重后 296）
- 其中 1 家 `ok` 但文本为空：sz000100 TCL科技（`total_chars=0`，`ai_exposure` 与 `ai_exposure_broad` 均为 NaN）
- `ai_exposure` / `ai_exposure_broad` 非缺失均为 **296** 家，与论文“剔除年报缺失或解析失败后回归样本 296 家”完全一致

**结论**：候选样本 **300 家**；年报解析成功（`status=='ok'`）**297 家**，其中文本有效（`total_chars>0`、AI 暴露度可计算）**296 家**；失败/缺失 4 家 = 2 家无年报 + 1 家解析失败 + 1 家解析成功但文本为空（TCL科技）。论文口径的 296 家即“解析成功且文本有效”的家数。

---

# 阶段：SYNTHESIZE（汇总）

### [57] 系统提示（synthesizer）

```text
你是实证研究项目的汇总者。根据各步骤的执行记录，给出最终答案。
要求：用简洁中文；必须逐项列出任务要求核对的关键数字，并说明是否与目标一致；
不要编造未在步骤记录中出现的数字。
```

## [58] 助手

**答案：候选样本 300 家；年报解析成功 297 家。**

逐项核对：

| 任务要求 | 关键数字 | 是否与目标一致 |
|---|---|---|
| AI 暴露度文本分析候选样本家数 | **300 家**（2021 年末流通市值前 300 的非金融 A 股） | 一致。`data/processed/ai_exposure.csv` 共 300 行，`symbol/code/name` 去重后均为 300，无重复；与论文第 45 行“选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本”一致 |
| 年报解析成功家数 | **297 家**（`status=='ok'`） | 一致。`status` 分布为 `ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363） |

补充说明（口径差异，非矛盾）：
- 论文正文未直接披露“解析成功 297 家”，只给出“剔除年报缺失或解析失败后，与财务控制变量匹配的回归样本为 296 家”。
- 297 家解析成功中，TCL科技（sz000100）`total_chars=0`、AI 暴露度为空，文本有效者为 **296 家**；再经与事件样本内连接、剔除控制变量缺失，主回归样本为 **296 家**，与论文“300 → 296”表述吻合。
- 因此：候选样本 300 家、解析成功 297 家、文本有效/回归样本 296 家，三者层级清晰，均与论文口径一致。

---

## 最终答案

**答案：候选样本 300 家；年报解析成功 297 家。**

逐项核对：

| 任务要求 | 关键数字 | 是否与目标一致 |
|---|---|---|
| AI 暴露度文本分析候选样本家数 | **300 家**（2021 年末流通市值前 300 的非金融 A 股） | 一致。`data/processed/ai_exposure.csv` 共 300 行，`symbol/code/name` 去重后均为 300，无重复；与论文第 45 行“选取 2021 年末流通市值排名前 300 的非金融 A 股作为文本分析样本”一致 |
| 年报解析成功家数 | **297 家**（`status=='ok'`） | 一致。`status` 分布为 `ok` 297、`no_report` 2（锦江酒店 sh600754、顾家家居 sh603816）、`parse_failed:LimitReachedError` 1（博腾股份 sz300363） |

补充说明（口径差异，非矛盾）：
- 论文正文未直接披露“解析成功 297 家”，只给出“剔除年报缺失或解析失败后，与财务控制变量匹配的回归样本为 296 家”。
- 297 家解析成功中，TCL科技（sz000100）`total_chars=0`、AI 暴露度为空，文本有效者为 **296 家**；再经与事件样本内连接、剔除控制变量缺失，主回归样本为 **296 家**，与论文“300 → 296”表述吻合。
- 因此：候选样本 300 家、解析成功 297 家、文本有效/回归样本 296 家，三者层级清晰，均与论文口径一致。
