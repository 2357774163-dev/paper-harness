**答案：**

在 GPT-4 事件样本（N=296）中，CAR[-5,5] 与两种口径 AI 暴露度的 Pearson 相关系数如下：

- **宽口径 AI 暴露度（每万字）：0.340**（精确值 0.3398）
- **核心口径 AI 暴露度（每万字）：0.292**（精确值 0.2923）

数据来源：`data/processed/table_correlation.csv`（由 `code/05_descriptive_and_figures.py` 生成，保留 3 位小数）。我另用 `data/processed/event_study_gpt4.csv` 与 `data/processed/ai_exposure.csv` 合并后重算，结果一致（0.3398 / 0.2923，N=296）。

补充：两种口径 AI 暴露度之间的相关系数为 0.813；CAR[-5,5] 与 CAR[-1,1]、CAR[-10,10] 的相关系数分别为 0.524、0.844。