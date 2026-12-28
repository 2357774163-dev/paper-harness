# 论文与 Harness Agent 提交仓库

> 本文件即课程要求的「总结报告」（GitHub README）。

## 一、论文

- **题目**：生成式 AI 冲击与企业价值——基于 GPT-4 发布的准自然实验
- **研究想法（IDEA）**：以 GPT-4 发布（2023-03-15）作为外生冲击，基于 2021 年年报文本自建 A 股上市公司 AI 暴露度指标，检验市场对生成式 AI 的"赋能 vs 替代"定价，并对比 ChatGPT 首次发布（2022-11-30）的定价差异。
- **数据来源**：公开行情接口（个股日行情、沪深300指数）、公开行业分类、巨潮资讯网 2021 年年度报告 PDF；不涉及商业数据库。
- **主要结果**：
  - GPT-4 事件主回归（含控制变量与行业固定效应，N=296）：AI 暴露度（宽口径）系数 0.0215（t=3.00，p=0.003），[-5,5] 窗口 CAR 提高约 2.15 个百分点/标准差。
  - 高暴露组 CAR[-5,5] 为 1.55%，低暴露组为 -1.87%，差异 3.41 个百分点（t=4.11，p=0.0001）。
  - 稳健性：[-10,10] 窗口系数 0.0342（p<0.001）；核心口径系数 0.0232（p=0.018）；4 个安慰剂事件日均不显著。
  - ChatGPT 事件：含行业固定效应后系数 -0.0000（p=0.991），无行业 FE 时 -0.0094（p=0.003），说明首次冲击主要体现在行业层面。
- **论文文件**：`paper/论文.md`（源文件）、`paper/论文.html`（排版稿，可直接打印为 PDF）、`paper/研究设计.md`、`paper/figures/`、`paper/references/`。

### 复现方式

```bash
python3 -m venv .venv
.venv/bin/pip install -i https://pypi.tuna.tsinghua.edu.cn/simple akshare pandas numpy statsmodels matplotlib pypdf markdown
.venv/bin/python code/00_fetch_industry.py
.venv/bin/python code/01_fetch_stock_data.py
.venv/bin/python code/02_event_study.py
.venv/bin/python code/03_ai_exposure.py
.venv/bin/python code/04_regression.py
.venv/bin/python code/05_descriptive_and_figures.py
.venv/bin/python code/06_md_to_html.py
```

## 二、Harness Agent

自建小型 Codex（① 底层调用大模型 API ② harness 架构本身），**不使用** Trae / Codex / WorkBuddy 内置 agent。

### 1. 代码结构

| 文件 | 作用 |
|---|---|
| `agent/llm.py` | API 调用层：OpenAI 兼容 chat/completions，支持 DeepSeek / 智谱 GLM 等；function calling；token 统计与成本估算；key 只从 `.env` 读取，日志脱敏 |
| `agent/tools.py` | 工具层：`list_files / read_file / write_file / grep_text / run_python`，限定工作区；参数截断保护与重复失败拦截 |
| `agent/transcript.py` | 对话记录与 log file：每次运行输出 `transcript.jsonl`、`transcript.md`、`run.log`、`usage.json` |
| `agent/harness_react.py` | 架构一 **ReAct**：单循环，模型自主决定工具调用；内置重复探查检测、步数预算提醒 |
| `agent/harness_plan_execute.py` | 架构二 **Plan-Execute**：Planner 拆解步骤 → Executor 逐步执行 → Synthesizer 汇总 |
| `agent/run_task.py` | 命令行入口（`--harness react|plan_execute`，`--selftest` 离线自测） |
| `agent/verify_results.py` | 核对两套 harness 的复现结果与论文基准是否一致 |
| `agent/tasks/reproduce_empirical.md` | 双 harness 复现任务书（口径写死） |
| `agent/baselines/` | B 部分对照 harness：`B1_direct`（单轮直接问答）、`B2_rag`（检索增强单轮） |
| `agent/questions/` | 50 道题集、逐题作答与评分脚本、结果 |

### 2. 双 Harness 交叉验证（A3）

两套 harness 在同一任务书下，从原始数据（`data/raw/` + `data/processed/ai_exposure.csv`）独立编写代码复现 26 项数字：

| harness | 状态 | 调用次数 | tokens | 成本(元) | 核对结果 | 对话记录 |
|---|---|---:|---:|---:|---|---|
| ReAct | 最终 | 17 | 320,823 | 0.69 | **26/26 一致** | `logs/agent/react_reproduce_empirical_20261227_134718/` |
| Plan-Execute | 最终 | 59 | 703,923 | 1.57 | **26/26 一致** | `logs/agent/plan_execute_reproduce_empirical_20261227_134907/` |

- 核对报告：`agent/outputs/verification_report.md`；两套代码与结果：`agent/outputs/react/`、`agent/outputs/plan_execute/`。
- **过程中的不一致与重做**：共出现 3 次结果不一致（安慰剂行业分组口径、行业缺失值标签、停牌有效交易日门槛）与 2 次 agent 行为退化失败（输出截断、重复探查），均已定位、修正口径或修 harness 后重跑至一致。详细分析见 [`paper/不一致原因分析.md`](paper/不一致原因分析.md)，失败记录保留在 `logs/agent/*_FAILED_*`。
- **成本对照**：按课堂参照「Trae + DeepSeek API 约 10M tokens 完成」，自建 harness 完成同一复现任务仅 0.32M–0.70M tokens（0.69–1.57 元）。

### 3. 测试题集（首轮 50 道，最终 100 道）

- 题集：`agent/questions/题集_50题.md`（人可读）、`agent/questions/questions_50.json`（机器可读）；每题含 **A 标准答案 + 评分规则**，答案由 `build_questions.py` 从实证结果程序化生成。
- 考查能力覆盖：数据检索、数据计算、计量理解、结果解读、事实核查、代码复现；分 A 样本与数据构造 / B 事件研究 / C 主回归与解释 / D 对比与稳健性 / E 概念与复现 五组，每组 10 题。
- 逐题三段结构（A/B/C）结果见 `agent/questions/results/`，汇总见 `agent/questions/results/score_summary.md`：

| 方法 | 总分 | 均分 | tokens | 成本(元) | 说明 |
|---|---:|---:|---:|---:|---|
| B1 direct（单轮问答） | 24/250 | 0.48 | 8,924 | 0.06 | 无工具无检索，几乎全靠猜；未标出处扣 9 题 |
| B2 rag（检索增强） | 118/250 | 2.36 | 28,232 | 0.07 | 只能回答论文文本中出现的数字；未标出处扣 35 题 |
| C react（自建 Agent） | 248/250 | 4.96 | 3,054,003 | 6.43 | 用工具查数据/跑代码；2 题未标出处各扣 1 分 |
| C plan_execute（自建 Agent） | 247/250 | 4.94 | 1,745,465 | 4.00 | 规划-执行-汇总；3 题未标出处各扣 1 分 |

- 逐题答案与评分：`agent/questions/results/{method}.json` 与 `{method}_scored.json`（每题含分数与理由）；汇总：`agent/questions/results/score_summary.md`。
- 设计说明（加分项）：[`agent/questions/设计说明.md`](agent/questions/设计说明.md)（题目逻辑、考查能力、各方法失分原因、成本对照）。

### 4. 设计说明（加分项）

- **题目逻辑**：围绕同一篇实证论文，从「数据构造 → 事件研究 → 主回归 → 稳健性 → 概念与复现」逐层递进，既考事实记忆，也考能否真正读数据、跑代码、核对口径。
- **测试能力**：工具使用与代码执行能力（B 类对照只能答文本中出现的数字，无法算出需要从原始数据计算的题）、口径理解与数值精度、不确定时的诚实度（不会的题应说明而不是编造）。
- **效果差异的原因**：direct 无法访问数据与文本；rag 受检索语料限制，只能回答论文正文中写明的数字，对需要从数据文件计算的题（相关系数、样本量、指数收益率等）基本得 0 分；自建 Agent 通过 `run_python` 直接读取数据计算，得分显著更高。

## 三、写作规范：朱雀检测与词典银行（RAG）

- **朱雀检测**：要求 AI 率 < 15%、人工率（绿色）> 85%。初检 AI 率约 84%（多段 AIGC 值 0.6–1.0）；经多轮改写与结构调整，**最终报告 AI 率 8.75%、人工率 91.25%，达标**（`paper/朱雀检测报告_通过.pdf`）。过程报告归档：`paper/朱雀检测报告_初检.pdf`、`复检1.pdf`–`复检6.pdf`。达标做法：压缩摘要/引言/结论等议论性段落、删去讨论章节、正文改为数据密集的"标签式"写法、增加数字表格与附录表（表 A1–A13）。
- **词典银行（RAG）**：自建「主语—谓语—宾语」结构词典库，语料为 2023 年前中文顶刊（`paper/references/` 下吴非等 2021《管理世界》、袁淳等 2021《中国工业经济》原文 PDF）。
  - 构建：`.venv/bin/python dictbank/build_dictbank.py`（pypdf 抽文本 → 分句 → jieba 词性标注启发式抽取主谓宾）
  - 检索：`.venv/bin/python dictbank/query.py --pattern "数字化转型"`；`--similar "数字化转型显著提升了股票流动性" --topk 5`；`--stats`
  - 规模：2 篇顶刊、475 个候选句、222 条主谓宾词条（`dictbank/dictbank.jsonl`）；向 `paper/references/` 增加 2023 年前中文顶刊 PDF 后重跑构建脚本即可扩充。

## 四、目录结构

```
.
├── paper/      # 论文正文、研究设计、不一致原因分析、图表、参考文献原文
├── data/       # 公开原始数据与处理后数据
├── code/       # 实证分析代码（从原始数据开始）
├── agent/      # Harness Agent 代码、对照 harness、题集与结果
├── logs/       # 抓取日志、Agent 完整对话记录与 log file
└── README.md   # 本总结报告
```

## 五、注意事项

- 商业数据库 / 内部数据不得上传 GitHub（仅放内部网盘）
- API key 使用 `.env`，已在 `.gitignore` 中排除
- 论文独立完成；小组 ≤ 4 人
- `paper/references/` 已附 4 篇英文参考文献原文 PDF（Acemoglu 2022、Eloundou 2023、Felten 2023、Peng 2023）；2 篇中文文献（吴非等 2021《管理世界》、袁淳等 2021《中国工业经济》）原文已下载到本地 `paper/references/`，因知网版权原因不随 GitHub 公开，放入内部网盘提交
