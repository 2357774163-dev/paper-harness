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

（待完成：Agent 代码 + 题集 + 评测结果）

- **Agent 说明**：自建小型 Codex（① 大模型 API 调用层 ② harness 架构），非 Trae/Codex/WorkBuddy 内置 agent
- **题集**：`agent/questions/`（最终 100 道，首轮 50 道）
- **每题结构**：A 标准答案 / B ≥2 个对照 harness+LLM 的答案与评分 / C 本 Agent 答案与分数

## 三、目录结构

```
.
├── paper/      # 论文正文、研究设计、图表、参考文献原文
├── data/       # 公开原始数据与处理后数据
├── code/       # 实证分析代码（从原始数据开始）
├── agent/      # Harness Agent 代码与题集
├── logs/       # 抓取日志、对话记录与 log file
└── README.md   # 本总结报告
```

## 四、注意事项

- 商业数据库 / 内部数据不得上传 GitHub（仅放内部网盘）
- API key 使用 `.env`，已在 `.gitignore` 中排除
- 论文独立完成；小组 ≤ 4 人
- `paper/references/` 已附 4 篇英文参考文献原文 PDF；2 篇中文文献（吴非等 2021、袁淳等 2021）原文需通过校内数据库下载后补入
