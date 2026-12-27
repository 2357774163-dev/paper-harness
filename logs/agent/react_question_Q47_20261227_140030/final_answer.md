**答案：0.813**

核心口径与宽口径 AI 暴露度之间的 Pearson 相关系数为 **0.813**（未四舍五入为 0.8134，Spearman 为 0.7825）。

- 样本：GPT-4 事件研究样本，N = 296（2021 年年报 AI 关键词词频，每万字）
- 口径：核心口径 = AI_CORE 关键词词频/总字数×10000；宽口径 = 核心 + AI_BROAD_EXTRA 关键词词频/总字数×10000
- 来源：`data/processed/table_correlation.csv`（由 `code/05_descriptive_and_figures.py` 生成，相关系数保留 3 位小数），已用 `data/processed/ai_exposure.csv` 与 `event_study_gpt4.csv` 独立复算验证

结果已写入 `results.json` 并读取确认。