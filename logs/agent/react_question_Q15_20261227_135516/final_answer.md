## 异常收益 AR 与累计异常收益 CAR 的计算公式

**1. 正常收益（市场模型）**

$$R_{it} = \alpha_i + \beta_i R_{mt} + \varepsilon_{it}$$

- $R_{it}$：个股 $i$ 在第 $t$ 日的日收益率（后复权收盘价 `close.pct_change()`）
- $R_{mt}$：市场收益率，取**沪深 300 指数**（000300）收盘价的日收益率
- 估计窗口：事件日前 **[-250, -30]** 个交易日，要求至少 **120** 个有效观测；$\hat\alpha_i,\hat\beta_i$ 由该窗口 OLS 估计

**2. 异常收益 AR**

$$AR_{it} = R_{it} - \left(\hat\alpha_i + \hat\beta_i R_{mt}\right)$$

**3. 累计异常收益 CAR**

$$CAR_i = \sum_{t \in W} AR_{it}$$

事件窗口 $W$ 分别为 **[-1,1]、[-5,5]、[-10,10]**。

**4. 停牌处理规则**

若个股在窗口内因停牌缺少交易日，则按有效交易日求和；有效交易日不少于窗口长度约 2/3 时保留 CAR，否则记为缺失：
- [-1,1] 至少 **3** 天
- [-5,5] 至少 **9** 天
- [-10,10] 至少 **16** 天

**代码对应**（`code/02_event_study.py`）：
- 第 65 行：`gwin["ar"] = gwin["ret"] - (alpha + beta * gwin["rm"])`
- 第 82 行：`rec[f"car_{k}"] = float(np.sum(vals)) if len(vals) >= MIN_DAYS[k] else np.nan`

**论文口径**（`paper/论文.md` 第 59–63 行、`paper/研究设计.md` 第 39–40 行）与上述公式完全一致。