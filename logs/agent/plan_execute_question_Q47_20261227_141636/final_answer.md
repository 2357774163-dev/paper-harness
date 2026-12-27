**答案：核心口径与宽口径 AI 暴露度的相关系数为 0.813。**

核对要点：
- 相关系数：**0.813**（Pearson，不加权，保留 3 位小数），与论文口径一致。
- 样本量：**N = 296**（GPT-4 事件样本，与主回归样本一致），与目标一致。
- 数据来源：`data/processed/table_correlation.csv`，由 `code/05_descriptive_and_figures.py` 计算。
- 独立复算：Pearson = 0.8134，与表中 0.813 一致；Spearman = 0.7825（论文未报告，仅作参考）。
- 变量口径：核心口径 `ai_exposure`（14 个核心关键词，每万字）、宽口径 `ai_exposure_broad`（核心 14 词 + 8 个应用层关键词，每万字），与论文表 2 列名对应。