**答案（ChatGPT 事件，2022-11-30，CAR[-5,5]，含行业固定效应，N=295，R²=0.391）**

- AI 暴露度（宽口径，z 标准化）系数：**-0.0000**（精确值 -0.000043，HC1 稳健标准误 0.0037）
- t 值：**-0.01**（精确值 -0.0116）
- p 值：**0.991**（精确值 0.9907）

即加入行业固定效应后完全不显著，与论文表 3 列（1）一致；对照无行业 FE 时系数 -0.0094（t=-3.01，p=0.003），说明 ChatGPT 首次冲击的定价主要体现在行业层面（支持 H2）。

（该结果由我按 `code/04_regression.py` 的口径，从 `data/processed/event_study_chatgpt.csv`、`ai_exposure.csv`、`industry_map.csv` 重新运行 OLS+HC1 得到，并与 `data/processed/regression_results.csv` 中 `C1_FE_m5p5` 行一致。）