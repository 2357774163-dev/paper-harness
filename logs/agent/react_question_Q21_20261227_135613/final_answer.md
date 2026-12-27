**主回归（GPT-4 事件，CAR[-5,5]，含控制变量与行业 FE，规格 M1_baseline_FE_m5p5）**

| 项目 | 数值 |
|---|---|
| AI 暴露度（宽口径，z）系数 | **0.0215**（0.02155） |
| HC1 稳健标准误 | **0.0072**（0.007186） |
| t 值 | **3.00**（2.999） |
| p 值 | **0.003**（0.0027） |
| R² | **0.359**（0.3589） |
| N | 296 |

来源：`data/processed/regression_results.csv`（M1 行）与 `data/processed/regression_summary.txt`（OLS 摘要，Covariance Type: HC1），与论文表 2 列（1）一致。经济含义：AI 暴露度每提高一个标准差，CAR[-5,5] 提高约 2.15 个百分点，在 1% 水平显著。