# Harness 对话记录：plan_execute / question_Q30

- 时间：2026-12-27T14:12:19
- harness：`plan_execute`
- task：`question_Q30`

---

## [1] 用户任务

请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：主回归结果支持哪一个假说？是「赋能」还是「替代」？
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

{"steps": [{"title": "查看仓库结构与论文", "goal": "列出工作区文件，定位论文正文（如 .tex/.pdf/.md）与主回归结果表（如 .tex/.csv/.dta），确认主回归对应的表格编号与变量口径。"}, {"title": "核对主回归结果与假说表述", "goal": "读取主回归表的核心系数、符号与显著性，并对照论文中「赋能」与「替代」两个假说的定义与预期符号，判断结果支持哪一个假说。"}, {"title": "给出结论", "goal": "用一句话给出最终答案：主回归支持「赋能」或「替代」假说，并附上关键系数/显著性等论文口径数值作为依据。"}]}

---

# 阶段：EXECUTE 步骤 1/2：查看仓库结构与论文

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
问题：主回归结果支持哪一个假说？是「赋能」还是「替代」？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看仓库结构与论文 —— 列出工作区文件，定位论文正文（如 .tex/.pdf/.md）与主回归结果表（如 .tex/.csv/.dta），确认主回归对应的表格编号与变量口径。
2. 核对主回归结果与假说表述 —— 读取主回归表的核心系数、符号与显著性，并对照论文中「赋能」与「替代」两个假说的定义与预期符号，判断结果支持哪一个假说。

已完成步骤的产出：
（无）

现在请执行【步骤 1】：查看仓库结构与论文
目标：列出工作区文件，定位论文正文（如 .tex/.pdf/.md）与主回归结果表（如 .tex/.csv/.dta），确认主回归对应的表格编号与变量口径。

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
FILE agent/outputs/plan_execute/step2_car_stats.py  (2649 bytes)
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
FILE agent/questions/results/plan_execute.json  (46063 bytes)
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
FILE code/step2_count_valid_car.py  (1432 bytes)
FILE code/step2_verify_broad_exposure.py  (2664 bytes)
FILE code/step3_broad_exposure_stats.py  (2097 bytes)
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
FILE logs/agent/plan_execute_question_Q06_20261227_140511/final_answer.md  (678 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/run.log  (2525 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/transcript.jsonl  (132634 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/transcript.md  (103959 bytes)
FILE logs/agent/plan_execute_question_Q06_20261227_140511/usage.json  (251 bytes)
DIR  logs/agent/plan_execute_question_Q07_20261227_140539
FILE logs/agent/plan_execute_question_Q07_20261227_140539/final_answer.md  (1669 bytes)
FILE logs/agent/plan_execute_question_Q07_20261227_140539/run.log  (2445 bytes)
FILE logs/agent/plan_execute_question_Q07_20261227_140539/transcript.jsonl  (116159 bytes)
FILE logs/agent/plan_execute_question_Q07_20261227_140539/transcript.md  (93440 bytes)
FILE logs/agent/plan_execute_question_Q07_20261227_140539/usage.json  (251 bytes)
DIR  logs/agent/plan_execute_question_Q08_20261227_140604
FILE logs/agent/plan_execute_question_Q08_20261227_140604/final_answer.md  (1181 bytes)
FILE logs/agent/plan_execute_question_Q08_20261227_140604/run.log  (2284 bytes)
FILE logs/agent/plan_execute_question_Q08_20261227_140604/transcript.jsonl  (97299 bytes)
FILE logs/agent/plan_execute_question_Q08_20261227_140604/transcript.md  (78204 bytes)
FILE logs/agent/plan_execute_question_Q08_20261227_140604/usage.json  (251 bytes)
DIR  logs/agent/plan_execute_question_Q09_20261227_140636
FILE logs/agent/plan_execute_question_Q09_20261227_140636/final_answer.md  (3099 bytes)
FILE logs/agent/plan_execute_question_Q09_20261227_140636/run.log  (2448 bytes)
FILE logs/agent/plan_execute_question_Q09_20261227_140636/transcript.jsonl  (119357 bytes)
FILE logs/agent/plan_execute_question_Q09_20261227_140636/transcript.md  (98699 bytes)
FILE logs/agent/plan_execute_question_Q09_20261227_140636/usage.json  (252 bytes)
DIR  logs/agent/plan_execute_question_Q10_20261227_140701
FILE logs/agent/plan_execute_question_Q10_20261227_140701/final_answer.md  (2196 bytes)
FILE logs/agent/plan_execute_question_Q10_20261227_140701/run.log  (1919 bytes)
FILE logs/agent/plan_execute_question_Q10_20261227_140701/transcript.jsonl  (94059 bytes)
FILE logs/agent/plan_execute_question_Q10_20261227_140701/transcript.md  (75553 bytes)
FILE logs/agent/plan_execute_question_Q10_20261227_140701/usage.json  (252 bytes)
DIR  logs/agent/plan_execute_question_Q11_20261227_140722
FILE logs/agent/plan_execute_question_Q11_20261227_140722/final_answer.md  (1203 bytes)
FILE logs/agent/plan_execute_question_Q11_20261227_140722/run.log  (1719 bytes)
FILE logs/agent/plan_execute_question_Q11_20261227_140722/transcript.jsonl  (73949 bytes)
FILE logs/agent/plan_execute_question_Q11_20261227_140722/transcript.md  (62571 bytes)
FILE logs/agent/plan_execute_question_Q11_20261227_140722/usage.json  (252 bytes)
DIR  logs/agent/plan_execute_question_Q12_20261227_140736
FILE logs/agent/plan_execute_question_Q12_20261227_140736/run.log  (1827 bytes)
FILE logs/agent/plan_execute_question_Q12_20261227_140736/transcript.jsonl  (69266 bytes)
FILE logs/agent/plan_execute_question_Q12_20261227_140736/transcript.md  (54919 bytes)
DIR  logs/agent/plan_execute_question_Q12_20261227_140757
FILE logs/agent/plan_execute_question_Q12_20261227_140757/final_answer.md  (716 bytes)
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

- 工具调用 `grep_text`：

```json
{"pattern": "假说|H1|H2|赋能|替代", "path": "paper", "glob": "*.md"}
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

### [16] 工具返回 `grep_text`

```text
paper/研究设计.md:9: GPT-4 发布（2023-03-15）作为一次外生的技术冲击，AI 暴露度不同的 A 股上市公司市场反应是否不同？市场是将其视为"效率赋能"还是"替代威胁"？与 ChatGPT 首次发布（2022-11-30）相比，市场定价有何变化？
paper/研究设计.md:11: ## 三、研究假说
paper/研究设计.md:13: - **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
paper/研究设计.md:14: - **H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
paper/论文.md:9: 2022 年 11 月 30 日，OpenAI 发布 ChatGPT，生成式人工智能首次以对话式产品形态进入大众视野；2023 年 3 月 15 日，能力显著跃升的 GPT-4 发布，标志着大语言模型从"可用"走向"好用"。这两次外生技术冲击不仅改变了劳动力市场预期，也迅速传导至资本市场。一个自然的问题是：面对生成式 AI 的冲击，企业价值究竟是被"赋能"还是被"替代"？市场能否在企业层面识别不同
paper/论文.md:11: 现有研究多从劳动力市场角度评估 AI 的冲击。Acemoglu et al.（2022）利用在线招聘数据发现，AI 暴露度高的企业在扩大 AI 招聘的同时减少了非 AI 岗位招聘；Felten et al.（2023）构建了基于大语言模型的职业与行业暴露度指标；Eloundou et al.（2023）估计大语言模型可能影响美国约 80% 的劳动者；Peng et al.（2023）发现 GitH
paper/论文.md:15: 本文余下部分安排如下：第二部分为文献综述与研究假说；第三部分为研究设计；第四部分为实证结果；第五部分为稳健性检验与进一步分析；第六部分为讨论与局限；第七部分为结论。
paper/论文.md:17: ## 二、文献综述与研究假说
paper/论文.md:27: ### （二）研究假说
paper/论文.md:29: 生成式 AI 对企业价值的影响存在两种竞争性解释。**赋能假说**认为，AI 暴露度高的企业能够更快地将大模型技术嵌入研发、生产、营销与管理流程，降低成本、提升效率，从而在冲击中获得更高的市场估值；**替代假说**认为，AI 暴露度高的企业其现有业务更容易被大模型替代，竞争壁垒被削弱，市场反应更负面。
paper/论文.md:33: **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内累计异常收益（CAR）越高。
paper/论文.md:35: **H2（首次冲击的行业层面定价）**：ChatGPT 首次发布时，市场对生成式 AI 的定价主要体现在行业层面；控制行业固定效应后，企业层面 AI 暴露度对 CAR 无显著解释力。
paper/论文.md:94: 表 2 报告了 GPT-4 发布事件的横截面回归结果。列（1）为加入控制变量与行业固定效应的基准回归，AI 暴露度（宽口径）的系数为 0.0215，稳健标准误为 0.0072，t 值为 3.00，p 值为 0.003，在 1% 水平上显著。经济含义上，AI 暴露度每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点。列（2）不加行业固定效应，系数为 0.0272（t=
paper/论文.md:121: 表 3 报告了 ChatGPT 发布事件（2022 年 11 月 30 日）的回归结果。列（1）加入行业固定效应后，AI 暴露度系数为 -0.0000（t=-0.01，p=0.991），完全不显著；列（2）不加行业固定效应时系数为 -0.0094（t=-3.01，p=0.003），显著为负；列（3）[-10,10] 窗口加入行业固定效应后仍不显著（p=0.808）。这一对比表明，ChatGPT 首
paper/论文.md:179: 本文结果支持"赋能假说"：GPT-4 发布后，市场在同一行业内给予 AI 暴露度更高的公司显著更高的异常收益。可能的解释是，GPT-4 展现出的通用推理与多模态能力使投资者相信，前期在 AI 领域有技术储备或应用布局的公司能够更快实现降本增效，从而提升企业价值。相比之下，ChatGPT 首次发布时，市场尚未形成对具体受益企业的清晰判断，反应更多体现在行业层面。
```

## [17] 助手

## 步骤 1 完成：仓库结构与论文定位

**论文正文**
- `paper/论文.md`（源文件，约 19.9 KB）、`paper/论文.html`（排版稿）、`paper/研究设计.md`、`paper/不一致原因分析.md`、`paper/figures/`、`paper/references/`（4 篇英文文献 PDF）。

**主回归结果表**
- 论文正文中的 **表 2** 是 GPT-4 发布事件（2023-03-15）的横截面主回归；**表 3** 是 ChatGPT 发布事件（2022-11-30）的对比回归。
- 数据文件：`data/processed/regression_results.csv`、`data/processed/regression_summary.txt`；回归代码：`code/04_regression.py`；核对脚本：`code/step4_verify_main_reg.py`。

**变量口径（据 README 与论文）**
- 被解释变量：事件窗口 CAR（基准为 [-5,5]，稳健性用 [-10,10]）。
- 核心解释变量：AI 暴露度（宽口径为主，核心口径为稳健性），基于 2021 年年报文本自建。
- 控制变量 + 行业固定效应；基准样本 N=296。
- 主回归基准系数：宽口径 AI 暴露度 **0.0215**（稳健标准误 0.0072，t=3.00，p=0.003，1% 显著）；不加行业 FE 为 0.0272。

**假说表述（`paper/论文.md` 第 27–35 行）**
- **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内 CAR 越高（预期系数为正）。
- **替代假说**：AI 暴露度高的公司业务更易被替代，市场反应更负面（预期系数为负）。
- **H2**：ChatGPT 首次发布时定价主要体现在行业层面，控制行业 FE 后企业层面暴露度无显著解释力。

**初步指向**：主回归系数为正且 1% 显著，与 H1（赋能）预期符号一致；论文结论段（第 179 行）亦明确写「本文结果支持"赋能假说"」。下一步将读取表 2 全部列与表 3 对照，确认符号与显著性后给出最终判断。

---

# 阶段：EXECUTE 步骤 2/2：核对主回归结果与假说表述

### [20] 系统提示（executor step 2）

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

## [21] 用户任务

总任务：
请回答下面这道关于本仓库实证论文（《生成式 AI 冲击与企业价值》）的问题。
优先用工具查看本仓库的数据、代码与论文得到确切答案，不要凭空猜测。
问题：主回归结果支持哪一个假说？是「赋能」还是「替代」？
要求：最终给出简洁答案；数值题给出数值（保留论文口径的小数位），文本题给出要点。

完整计划：
1. 查看仓库结构与论文 —— 列出工作区文件，定位论文正文（如 .tex/.pdf/.md）与主回归结果表（如 .tex/.csv/.dta），确认主回归对应的表格编号与变量口径。
2. 核对主回归结果与假说表述 —— 读取主回归表的核心系数、符号与显著性，并对照论文中「赋能」与「替代」两个假说的定义与预期符号，判断结果支持哪一个假说。

已完成步骤的产出：
[步骤 1] 产出：
## 步骤 1 完成：仓库结构与论文定位

**论文正文**
- `paper/论文.md`（源文件，约 19.9 KB）、`paper/论文.html`（排版稿）、`paper/研究设计.md`、`paper/不一致原因分析.md`、`paper/figures/`、`paper/references/`（4 篇英文文献 PDF）。

**主回归结果表**
- 论文正文中的 **表 2** 是 GPT-4 发布事件（2023-03-15）的横截面主回归；**表 3** 是 ChatGPT 发布事件（2022-11-30）的对比回归。
- 数据文件：`data/processed/regression_results.csv`、`data/processed/regression_summary.txt`；回归代码：`code/04_regression.py`；核对脚本：`code/step4_verify_main_reg.py`。

**变量口径（据 README 与论文）**
- 被解释变量：事件窗口 CAR（基准为 [-5,5]，稳健性用 [-10,10]）。
- 核心解释变量：AI 暴露度（宽口径为主，核心口径为稳健性），基于 2021 年年报文本自建。
- 控制变量 + 行业固定效应；基准样本 N=296。
- 主回归基准系数：宽口径 AI 暴露度 **0.0215**（稳健标准误 0.0072，t=3.00，p=0.003，1% 显著）；不加行业 FE 为 0.0272。

**假说表述（`paper/论文.md` 第 27–35 行）**
- **H1（赋能假说）**：GPT-4 发布后，AI 暴露度越高的公司，事件窗口内 CAR 越高（预期系数为正）。
- **替代假说**：AI 暴露度高的公司业务更易被替代，市场反应更负面（预期系数为负）。
- **H2**：ChatGPT 首次发布时定价主要体现在行业层面，控制行业 FE 后企业层面暴露度无显著解释力。

**初步指向**：主回归系数为正且 1% 显著，与 H1（赋能）预期符号一致；论文结论段（第 179 行）亦明确写「本文结果支持"赋能假说"」。下一步将读取表 2 全部列与表 3 对照，确认符号与显著性后给出最终判断。

现在请执行【步骤 2】：核对主回归结果与假说表述
目标：读取主回归表的核心系数、符号与显著性，并对照论文中「赋能」与「替代」两个假说的定义与预期符号，判断结果支持哪一个假说。

## [22] 助手

我会读取论文中的假说表述和主回归表，以核对系数、符号与显著性。

- 工具调用 `read_file`：

```json
{"path": "paper/论文.md", "start_line": 1, "max_lines": 120}
```

- 工具调用 `read_file`：

```json
{"path": "data/processed/regression_summary.txt"}
```

### [23] 工具返回 `read_file`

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
...[还有 88 行]
```

### [24] 工具返回 `read_file`

```text
1	
2	=== M1_baseline_FE_m5p5 | dep=car_m5p5 | key=ai_broad_z | FE=True | N=296 | R2=0.359 ===
3	
4	                            OLS Regression Results                            
5	==============================================================================
6	Dep. Variable:               car_m5p5   R-squared:                       0.359
7	Model:                            OLS   Adj. R-squared:                  0.294
8	Method:                 Least Squares   F-statistic:                     4.281
9	Date:                Sun, 27 Dec 2026   Prob (F-statistic):           2.20e-10
10	Time:                        14:11:41   Log-Likelihood:                 419.63
11	No. Observations:                 296   AIC:                            -783.3
12	Df Residuals:                     268   BIC:                            -679.9
13	Df Model:                          27                                         
14	Covariance Type:                  HC1                                         
15	==============================================================================
16	                 coef    std err          z      P>|z|      [0.025      0.975]
17	------------------------------------------------------------------------------
18	const          0.2005      0.141      1.425      0.154      -0.075       0.476
19	ai_broad_z     0.0215      0.007      2.999      0.003       0.007       0.036
20	size          -0.0061      0.006     -1.070      0.284      -0.017       0.005
21	turnover       0.3274      0.804      0.407      0.684      -1.248       1.903
22	vol           -4.6382      1.089     -4.259      0.000      -6.773      -2.504
23	momentum      -0.0864      0.024     -3.536      0.000      -0.134      -0.039
24	beta           0.0360      0.021      1.729      0.084      -0.005       0.077
25	ind_仪器仪表       0.0262      0.029      0.894      0.372      -0.031       0.084
26	ind_其他         0.0086      0.012      0.704      0.482      -0.015       0.033
27	ind_其它行业       0.0042      0.017      0.252      0.801      -0.029       0.037
28	ind_化工行业      -0.0106      0.013     -0.827      0.409      -0.036       0.015
29	ind_化纤行业      -0.0334      0.030     -1.115      0.265      -0.092       0.025
30	ind_医疗器械       0.0175      0.018      0.981      0.327      -0.017       0.052
31	ind_发电设备       0.0044      0.025      0.175      0.861      -0.045       0.054
32	ind_商业百货       0.0588      0.018      3.219      0.001       0.023       0.095
33	ind_建筑建材       0.0415      0.015      2.834      0.005       0.013       0.070
34	ind_房地产        0.0247      0.012      2.052      0.040       0.001       0.048
35	ind_有色金属       0.0159      0.016      1.019      0.308      -0.015       0.046
36	ind_未知         0.0401      0.014      2.944      0.003       0.013       0.067
37	ind_机械行业      -0.0216      0.019     -1.152      0.249      -0.058       0.015
38	ind_汽车制造      -0.0018      0.020     -0.092      0.927      -0.040       0.036
39	ind_煤炭行业       0.0130      0.012      1.063      0.288      -0.011       0.037
40	ind_生物制药       0.0251      0.014      1.771      0.077      -0.003       0.053
41	ind_电力行业       0.0166      0.009      1.886      0.059      -0.001       0.034
42	ind_电器行业      -0.0174      0.019     -0.912      0.362      -0.055       0.020
43	ind_电子信息       0.0637      0.019      3.276      0.001       0.026       0.102
44	ind_电子器件       0.0320      0.018      1.821      0.069      -0.002       0.066
45	ind_酿酒行业      -0.0007      0.016     -0.043      0.966      -0.032       0.031
46	==============================================================================
47	Omnibus:                       81.088   Durbin-Watson:                   2.034
48	Prob(Omnibus):                  0.000   Jarque-Bera (JB):              287.421
49	Skew:                           1.144   Prob(JB):                     3.87e-63
50	Kurtosis:                       7.250   Cond. No.                     7.15e+03
51	==============================================================================
52	
53	Notes:
54	[1] Standard Errors are heteroscedasticity robust (HC1)
55	[2] The condition number is large, 7.15e+03. This might indicate that there are
56	strong multicollinearity or other numerical problems.
57	
58	=== M2_noFE_m5p5 | dep=car_m5p5 | key=ai_broad_z | FE=False | N=296 | R2=0.271 ===
59	
60	                            OLS Regression Results                            
61	==============================================================================
62	Dep. Variable:               car_m5p5   R-squared:                       0.271
63	Model:                            OLS   Adj. R-squared:                  0.256
64	Method:                 Least Squares   F-statistic:                     10.52
65	Date:                Sun, 27 Dec 2026   Prob (F-statistic):           1.47e-10
66	Time:                        14:11:41   Log-Likelihood:                 400.67
67	No. Observations:                 296   AIC:                            -787.3
68	Df Residuals:                     289   BIC:                            -761.5
69	Df Model:                           6                                         
70	Covariance Type:                  HC1                                         
71	==============================================================================
72	                 coef    std err          z      P>|z|      [0.025      0.975]
73	------------------------------------------------------------------------------
74	const          0.1982      0.132      1.503      0.133      -0.060       0.457
75	ai_broad_z     0.0272      0.006      4.775      0.000       0.016       0.038
76	size          -0.0056      0.005     -1.084      0.278      -0.016       0.005
77	turnover      -0.0614      0.715     -0.086      0.932      -1.462       1.339
78	vol           -3.6645      0.993     -3.689      0.000      -5.612      -1.717
79	momentum      -0.0921      0.023     -3.973      0.000      -0.137      -0.047
80	beta           0.0269      0.017      1.570      0.116      -0.007       0.060
81	==============================================================================
82	Omnibus:                       67.337   Durbin-Watson:                   1.997
83	Prob(Omnibus):                  0.000   Jarque-Bera (JB):              200.257
84	Skew:                           1.000   Prob(JB):                     3.27e-44
85	Kurtosis:                       6.498   Cond. No.                     6.60e+03
86	==============================================================================
87	
88	Notes:
89	[1] Standard Errors are heteroscedasticity robust (HC1)
90	[2] The condition number is large, 6.6e+03. This might indicate that there are
91	strong multicollinearity or other numerical problems.
92	
93	=== M3_FE_m1p1 | dep=car_m1p1 | key=ai_broad_z | FE=True | N=296 | R2=0.245 ===
94	
95	                            OLS Regression Results                            
96	==============================================================================
97	Dep. Variable:               car_m1p1   R-squared:                       0.245
98	Model:                            OLS   Adj. R-squared:                  0.169
99	Method:                 Least Squares   F-statistic:                     4.180
100	Date:                Sun, 27 Dec 2026   Prob (F-statistic):           4.68e-10
101	Time:                        14:11:41   Log-Likelihood:                 655.62
102	No. Observations:                 296   AIC:                            -1255.
103	Df Residuals:                     268   BIC:                            -1152.
104	Df Model:                          27                                         
105	Covariance Type:                  HC1                                         
106	==============================================================================
107	                 coef    std err          z      P>|z|      [0.025      0.975]
108	------------------------------------------------------------------------------
109	const          0.0748      0.053      1.425      0.154      -0.028       0.178
110	ai_broad_z     0.0025      0.002      1.278      0.201      -0.001       0.006
111	size          -0.0026      0.002     -1.291      0.197      -0.007       0.001
112	turnover      -0.0683      0.273     -0.250      0.802      -0.603       0.466
113	vol           -1.6934      0.449     -3.768      0.000      -2.574      -0.812
114	momentum      -0.0206      0.010     -2.094      0.036      -0.040      -0.001
115	beta           0.0193      0.009      2.115      0.034       0.001       0.037
116	ind_仪器仪表       0.0040      0.011      0.371      0.711      -0.017       0.025
117	ind_其他         0.0037      0.007      0.502      0.616      -0.011       0.018
118	ind_其它行业       0.0042      0.009      0.469      0.639      -0.013       0.022
119	ind_化工行业      -0.0043      0.008     -0.536      0.592      -0.020       0.011
120	ind_化纤行业      -0.0057      0.010     -0.576      0.565      -0.025       0.014
121	ind_医疗器械       0.0123      0.013      0.969      0.332      -0.013       0.037
122	ind_发电设备       0.0052      0.012      0.416      0.678      -0.019       0.030
123	ind_商业百货       0.0156      0.011      1.424      0.154      -0.006       0.037
124	ind_建筑建材       0.0366      0.013      2.858      0.004       0.011       0.062
125	ind_房地产        0.0292      0.010      3.037      0.002       0.010       0.048
126	ind_有色金属       0.0014      0.011      0.135      0.893      -0.019       0.022
127	ind_未知         0.0178      0.008      2.166      0.030       0.002       0.034
128	ind_机械行业      -0.0100      0.015     -0.685      0.494      -0.039       0.019
129	ind_汽车制造       0.0079      0.009      0.886      0.376      -0.010       0.025
130	ind_煤炭行业       0.0011      0.008      0.131      0.896      -0.015       0.018
131	ind_生物制药       0.0199      0.009      2.123      0.034       0.002       0.038
132	ind_电力行业       0.0369      0.010      3.763      0.000       0.018       0.056
133	ind_电器行业      -0.0130      0.014     -0.956      0.339      -0.040       0.014
134	ind_电子信息      -0.0024      0.010     -0.243      0.808      -0.022       0.017
135	ind_电子器件       0.0128      0.012      1.091      0.275      -0.010       0.036
136	ind_酿酒行业       0.0041      0.009      0.446      0.656      -0.014       0.022
137	==============================================================================
138	Omnibus:                       46.285   Durbin-Watson:                   1.775
139	Prob(Omnibus):                  0.000   Jarque-Bera (JB):              117.127
140	Skew:                           0.732   Prob(JB):                     3.68e-26
141	Kurtosis:                       5.711   Cond. No.                     7.15e+03
142	==============================================================================
143	
144	Notes:
145	[1] Standard Errors are heteroscedasticity robust (HC1)
146	[2] The condition number is large, 7.15e+03. This might indicate that there are
147	strong multicollinearity or other numerical problems.
148	
149	=== M4_FE_m10p10 | dep=car_m10p10 | key=ai_broad_z | FE=True | N=296 | R2=0.399 ===
150	
151	                            OLS Regression Results                            
152	==============================================================================
153	Dep. Variable:             car_m10p10   R-squared:                       0.399
154	Model:                            OLS   Adj. R-squared:                  0.338
155	Method:                 Least Squares   F-statistic:                     4.989
156	Date:                Sun, 27 Dec 2026   Prob (F-statistic):           1.16e-12
157	Time:                        14:11:41   Log-Likelihood:                 340.17
158	No. Observations:                 296   AIC:                            -624.3
159	Df Residuals:                     268   BIC:                            -521.0
160	Df Model:                          27                                         
161	Covariance Type:                  HC1                                         
162	==============================================================================
163	                 coef    std err          z      P>|z|      [0.025      0.975]
164	------------------------------------------------------------------------------
165	const          0.0280      0.175      0.160      0.873      -0.315       0.371
166	ai_broad_z     0.0342      0.009      3.973      0.000       0.017       0.051
167	size           0.0027      0.007      0.389      0.697      -0.011       0.016
168	turnover       0.8978      1.019      0.881      0.378      -1.100       2.896
169	vol           -6.2857      1.469     -4.279      0.000      -9.165      -3.406
170	momentum      -0.1027      0.036     -2.832      0.005      -0.174      -0.032
171	beta           0.0276      0.028      0.983      0.325      -0.027       0.083
172	ind_仪器仪表       0.0025      0.037      0.068      0.945      -0.070       0.075
173	ind_其他        -0.0251      0.015     -1.726      0.084      -0.054       0.003
174	ind_其它行业      -0.0156      0.017     -0.906      0.365      -0.049       0.018
175	ind_化工行业      -0.0288      0.021     -1.375      0.169      -0.070       0.012
176	ind_化纤行业       0.0236      0.055      0.431      0.666      -0.084       0.131
177	ind_医疗器械      -0.0123      0.025     -0.497      0.619      -0.061       0.036
178	ind_发电设备       0.0034      0.025      0.134      0.893      -0.046       0.053
179	ind_商业百货       0.0764      0.027      2.844      0.004       0.024       0.129
180	ind_建筑建材       0.0522      0.021      2.427      0.015       0.010       0.094
181	ind_房地产       -0.0271      0.020     -1.371      0.170      -0.066       0.012
182	ind_有色金属       0.0099      0.027      0.366      0.714      -0.043       0.063
183	ind_未知         0.0252      0.018      1.392      0.164      -0.010       0.061
184	ind_机械行业      -0.0314      0.029     -1.077      0.281      -0.089       0.026
185	ind_汽车制造      -0.0130      0.027     -0.477      0.633      -0.066       0.040
186	ind_煤炭行业      -0.0024      0.015     -0.161      0.872      -0.031       0.027
187	ind_生物制药      -0.0042      0.019     -0.218      0.827      -0.042       0.034
188	ind_电力行业       0.0044      0.016      0.284      0.776      -0.026       0.035
189	ind_电器行业      -0.0323      0.035     -0.935      0.350      -0.100       0.035
190	ind_电子信息       0.0781      0.028      2.758      0.006       0.023       0.134
191	ind_电子器件       0.0354      0.022      1.618      0.106      -0.007       0.078
192	ind_酿酒行业       0.0117      0.022      0.542      0.588      -0.031       0.054
193	==============================================================================
194	Omnibus:                       47.097   Durbin-Watson:                   1.965
195	Prob(Omnibus):                  0.000   Jarque-Bera (JB):              122.671
196	Skew:                           0.735   Prob(JB):                     2.30e-27
197	Kurtosis:                       5.790   Cond. No.                     7.15e+03
198	==============================================================================
199	
200	Notes:
...[还有 624 行]
```

## [25] 助手

现在我来核对核心口径的回归结果（M5）和论文的结论部分。

- 工具调用 `grep_text`：

```json
{"pattern": "M5|ai_core_z|核心口径", "path": "data/processed/regression_summary.txt"}
```

- 工具调用 `read_file`：

```json
{"path": "paper/论文.md", "start_line": 119, "max_lines": 90}
```

### [26] 工具返回 `grep_text`

```text
data/processed/regression_summary.txt:205: === M5_FE_core_measure | dep=car_m5p5 | key=ai_z | FE=True | N=296 | R2=0.373 ===
```

### [27] 工具返回 `read_file`

```text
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
201	| AI 暴露度（核心口径） | 14 个核心 AI 关键词词频 / 年报总字符数 × 10000 |
202	| AI 暴露度（宽口径） | 核心关键词 + 8 个应用层关键词词频 / 年报总字符数 × 10000 |
203	| 规模 | ln(事件前一日成交额 / 换手率)，近似流通市值 |
204	| 换手率 | 估计窗口内日均换手率 |
205	| 波动率 | 估计窗口内日收益率标准差 |
206	| 动量 | 估计窗口内累计收益率 |
207	| Beta | 市场模型估计的 β 系数 |
208	| 行业固定效应 | 回归样本中观测数 ≥ 5 的行业单独设虚拟变量，其余归入"其他"；未匹配到行业分类的记为"未知"，同样参与 ≥ 5 的判定 |
```

## [28] 助手

（无文本，发起工具调用）

- 工具调用 `read_file`：

```json
{"path": "data/processed/regression_summary.txt", "start_line": 205, "max_lines": 30}
```

### [29] 工具返回 `read_file`

```text
205	=== M5_FE_core_measure | dep=car_m5p5 | key=ai_z | FE=True | N=296 | R2=0.373 ===
206	
207	                            OLS Regression Results                            
208	==============================================================================
209	Dep. Variable:               car_m5p5   R-squared:                       0.373
210	Model:                            OLS   Adj. R-squared:                  0.310
211	Method:                 Least Squares   F-statistic:                     4.604
212	Date:                Sun, 27 Dec 2026   Prob (F-statistic):           1.99e-11
213	Time:                        14:11:42   Log-Likelihood:                 422.99
214	No. Observations:                 296   AIC:                            -790.0
215	Df Residuals:                     268   BIC:                            -686.7
216	Df Model:                          27                                         
217	Covariance Type:                  HC1                                         
218	==============================================================================
219	                 coef    std err          z      P>|z|      [0.025      0.975]
220	------------------------------------------------------------------------------
221	const          0.2028      0.139      1.457      0.145      -0.070       0.476
222	ai_z           0.0232      0.010      2.377      0.017       0.004       0.042
223	size          -0.0065      0.006     -1.166      0.244      -0.018       0.004
224	turnover       0.2760      0.785      0.352      0.725      -1.262       1.814
225	vol           -4.4900      1.067     -4.209      0.000      -6.581      -2.399
226	momentum      -0.0868      0.023     -3.776      0.000      -0.132      -0.042
227	beta           0.0384      0.020      1.953      0.051      -0.000       0.077
228	ind_仪器仪表       0.0420      0.031      1.377      0.169      -0.018       0.102
229	ind_其他         0.0135      0.012      1.153      0.249      -0.009       0.036
230	ind_其它行业       0.0097      0.016      0.594      0.552      -0.022       0.042
231	ind_化工行业      -0.0089      0.013     -0.695      0.487      -0.034       0.016
232	ind_化纤行业      -0.0273      0.028     -0.980      0.327      -0.082       0.027
233	ind_医疗器械       0.0123      0.019      0.647      0.518      -0.025       0.050
234	ind_发电设备       0.0192      0.024      0.791      0.429      -0.028       0.067
...[还有 590 行]
```

## [30] 助手

## 步骤 2 完成：主回归结果与假说核对

**主回归（表 2，GPT-4 发布事件，被解释变量 CAR[-5,5]，N=296）**

| 列 | 设定 | AI 暴露度系数 | 稳健标准误 | t | p | 显著性 |
|---|---|---:|---:|---:|---:|---|
| (1) | 宽口径 + 控制变量 + 行业 FE（基准） | **0.0215** | 0.0072 | 3.00 | 0.003 | 1% |
| (2) | 宽口径，不加行业 FE | 0.0272 | 0.0057 | 4.78 | <0.001 | 1% |
| (3) | 宽口径，CAR[-1,1] | 0.0025 | 0.0020 | 1.28 | 0.201 | 不显著 |
| (4) | 宽口径，CAR[-10,10] | 0.0342 | 0.0086 | 3.97 | <0.001 | 1% |
| (5) | 核心口径 + 行业 FE | 0.0232 | 0.0097 | 2.38 | 0.017 | 5% |

以上数值与 `data/processed/regression_summary.txt` 中 M1–M5 的原始输出一致（M1: ai_broad_z=0.0215, p=0.003；M2: 0.0272, p=0.000；M3: 0.0025, p=0.201；M4: 0.0342, p=0.000；M5: ai_z=0.0232, p=0.017）。

**假说对照**
- 赋能假说（H1）：预期系数**为正**——AI 暴露度越高，CAR 越高。
- 替代假说：预期系数**为负**——高暴露公司业务易被替代，市场反应更负面。

**判断**：主回归核心系数为**正**（0.0215，1% 显著），且更换口径（0.0232，5% 显著）、更换窗口（[-10,10] 为 0.0342，1% 显著）、去掉行业 FE（0.0272，1% 显著）后符号与显著性均一致；分组比较中高暴露组 CAR 比低暴露组高 3.41 个百分点（t=4.11，p=0.0001）。符号与赋能假说预期一致、与替代假说预期相反。论文第 94 行与第 179 行亦明确表述「上述结果支持 H1 的赋能假说」「本文结果支持"赋能假说"」。

**结论：主回归结果支持「赋能」假说，不支持「替代」假说。**

---

# 阶段：SYNTHESIZE（汇总）

### [33] 系统提示（synthesizer）

```text
你是实证研究项目的汇总者。根据各步骤的执行记录，给出最终答案。
要求：用简洁中文；必须逐项列出任务要求核对的关键数字，并说明是否与目标一致；
不要编造未在步骤记录中出现的数字。
```

## [34] 助手

## 最终答案

**主回归结果支持「赋能」假说，不支持「替代」假说。**

### 关键数字核对（论文口径）

| 项目 | 数值 | 是否与目标一致 |
|---|---|---|
| 基准回归（表2列1）AI 暴露度系数 | **0.0215** | 一致（正号，符合赋能预期） |
| 稳健标准误 / t / p | 0.0072 / 3.00 / 0.003 | 一致（1% 显著） |
| 样本量 N | 296 | 一致 |
| 不加行业 FE（列2） | 0.0272（p<0.001） | 一致（正、1% 显著） |
| CAR[-10,10]（列4） | 0.0342（p<0.001） | 一致（正、1% 显著） |
| 核心口径（列5） | 0.0232（p=0.017） | 一致（正、5% 显著） |
| CAR[-1,1]（列3） | 0.0025（p=0.201） | 不显著，但符号仍为正，不构成反证 |
| 高暴露组 vs 低暴露组 CAR 差 | 3.41 个百分点（t=4.11，p=0.0001） | 一致（高暴露组更高） |

### 判断依据
- 赋能假说（H1）预期系数为**正**；替代假说预期系数为**负**。
- 主回归核心系数为 **+0.0215**，1% 显著；更换口径、窗口、是否加行业 FE 后符号与显著性均保持一致，均指向正向效应。
- 论文正文（第 94、179 行）亦明确表述「支持 H1 的赋能假说」。

**结论：主回归结果支持「赋能」假说。**

---

## 最终答案

## 最终答案

**主回归结果支持「赋能」假说，不支持「替代」假说。**

### 关键数字核对（论文口径）

| 项目 | 数值 | 是否与目标一致 |
|---|---|---|
| 基准回归（表2列1）AI 暴露度系数 | **0.0215** | 一致（正号，符合赋能预期） |
| 稳健标准误 / t / p | 0.0072 / 3.00 / 0.003 | 一致（1% 显著） |
| 样本量 N | 296 | 一致 |
| 不加行业 FE（列2） | 0.0272（p<0.001） | 一致（正、1% 显著） |
| CAR[-10,10]（列4） | 0.0342（p<0.001） | 一致（正、1% 显著） |
| 核心口径（列5） | 0.0232（p=0.017） | 一致（正、5% 显著） |
| CAR[-1,1]（列3） | 0.0025（p=0.201） | 不显著，但符号仍为正，不构成反证 |
| 高暴露组 vs 低暴露组 CAR 差 | 3.41 个百分点（t=4.11，p=0.0001） | 一致（高暴露组更高） |

### 判断依据
- 赋能假说（H1）预期系数为**正**；替代假说预期系数为**负**。
- 主回归核心系数为 **+0.0215**，1% 显著；更换口径、窗口、是否加行业 FE 后符号与显著性均保持一致，均指向正向效应。
- 论文正文（第 94、179 行）亦明确表述「支持 H1 的赋能假说」。

**结论：主回归结果支持「赋能」假说。**
