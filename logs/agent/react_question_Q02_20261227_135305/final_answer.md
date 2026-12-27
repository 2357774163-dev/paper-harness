**答案：**

- **AI 暴露度文本分析的候选样本：300 家**（2021 年末流通市值排名前 300 的非金融 A 股，见 `code/03_ai_exposure.py` 中 `TOP_N = 300`，日志 `logs/fetch_ai_exposure.log` 记录 `top 300 stocks by 2021-12-31 float mcap`）。
- **年报解析成功：297 家**（`data/processed/ai_exposure.csv` 共 300 行，`status == "ok"` 为 297 家；其余 3 家为 2 家 `no_report`（未找到年报）与 1 家 `parse_failed:LimitReachedError`（PDF 解析失败））。

补充口径：剔除年报缺失/解析失败后，再与财务控制变量匹配，最终回归样本为 296 家公司（论文第（一）节样本与数据）。