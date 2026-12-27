**答案：均值 0.4393，中位数 0.0979**（宽口径 AI 暴露度，单位为每万字词频，未取对数）。

- 样本：GPT-4 事件主回归样本（含控制变量与行业固定效应，N=296）。
- 来源：`data/processed/table_descriptive.csv`（由 `code/05_descriptive_and_figures.py` 生成）；我按 `code/04_regression.py` 中 `prep()` 的样本口径独立复算，得到 N=296、均值 0.439280、中位数 0.097894，与论文表 1 一致（标准差 1.1551，最大值 11.1856）。
- 结果已写入 `results.json`。