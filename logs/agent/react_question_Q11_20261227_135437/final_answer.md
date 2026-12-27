**答案：**

- **主事件日：2023 年 3 月 15 日**（GPT-4 发布日）
- **对比事件日：2022 年 11 月 30 日**（ChatGPT 首次发布日）

依据（已核对仓库）：
- `paper/论文.md` 第 57 行：「主事件为 GPT-4 发布日 2023 年 3 月 15 日；对比事件为 ChatGPT 发布日 2022 年 11 月 30 日」；`paper/研究设计.md` 第 29–30 行同。
- `code/04_regression.py` 文件头注释：「主事件：GPT-4 发布 2023-03-15」「对比事件：ChatGPT 发布 2022-11-30」。
- 数据文件确认：`data/processed/event_study_gpt4.csv` 的 `event_date` 唯一值为 `2023-03-15`（N=3677）；`data/processed/event_study_chatgpt.csv` 为 `2022-11-30`（N=3677）。

补充：4 个安慰剂事件日为 2022-06-15、2022-08-17、2022-09-15、2022-10-19（`data/processed/event_study_placebo.csv`）。