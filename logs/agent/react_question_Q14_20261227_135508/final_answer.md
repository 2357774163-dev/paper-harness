**答案：沪深 300 指数（日收益率）**

- 论文 §三（三）明确写道：“以沪深 300 指数收益率为市场收益，采用市场模型估计正常收益：$R_{it} = \alpha_i + \beta_i R_{mt} + \varepsilon_{it}$”。
- 数据来源为 `data/raw/index_000300.csv`（沪深 300 指数日行情）；代码 `code/02_event_study.py` 用 `idx["close"].pct_change()` 构造市场收益 `rm`，再计算 $AR_{it} = R_{it} - (\hat\alpha_i + \hat\beta_i R_{mt})$。
- 配套设定：估计窗口 [-250, -30]（至少 120 个有效观测），事件窗口 [-1,1]、[-5,5]、[-10,10]。

结果已写入 `results.json`。