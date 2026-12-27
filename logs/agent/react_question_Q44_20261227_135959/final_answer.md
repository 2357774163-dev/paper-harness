**答案：回归中的 AI 暴露度变量先取对数，再在回归样本内做 z-score 标准化。**

具体做法（见 `code/04_regression.py` 的 `prep()` 与 `zscore()`，以及 `paper/论文.md` 第 53 行、`paper/研究设计.md` 第 46 行）：

1. **原始指标**：`AIExposure_i = AI 关键词出现次数_i / 年报总字符数_i × 10000`（每万字词频），分核心口径（14 词）与宽口径（14+8 词）。
2. **取对数**：`ai_log = ln(1 + ai_exposure)`（宽口径为 `ai_broad_log = ln(1 + ai_exposure_broad)`），用 `log1p` 处理大量零值。
3. **z-score 标准化**：`ai_z = (ai_log − mean) / std(ddof=1)`，均值和标准差在**回归样本内**计算（GPT-4 事件 N=296；ChatGPT 事件样本内各自计算）。
4. **安慰剂检验**：4 个安慰剂事件日样本纵向合并后，AI 暴露度在**每个事件子样本内分别**做 z-score（`groupby("event").transform(zscore)`），行业 FE 分组则在合并样本中统一确定。

因此回归系数可解释为“AI 暴露度每提高一个标准差”的效应：主回归系数 0.0215（t=3.00，p=0.003），即 CAR[-5,5] 提高约 2.15 个百分点。