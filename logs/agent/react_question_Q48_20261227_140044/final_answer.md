**答案：按编号顺序依次运行 `code/` 下的 7 个脚本（00 → 06），依赖关系如下：**

```bash
python code/00_fetch_industry.py            # 抓行业分类 → data/raw/industry_map.csv
python code/01_fetch_stock_data.py          # 抓个股日行情+沪深300 → data/raw/stock_list.csv, stock_daily.csv.gz, index_000300.csv
python code/02_event_study.py               # 市场模型 AR/CAR → data/processed/event_study_{chatgpt,gpt4,placebo}.csv
python code/03_ai_exposure.py               # 年报PDF词频 → data/processed/ai_exposure.csv
python code/04_regression.py                # 主回归+稳健性 → regression_results.csv / regression_summary.txt
python code/05_descriptive_and_figures.py   # 描述统计/相关系数/AR路径图 → table_*.csv, ar_path_by_group*.csv, paper/figures/*.png
python code/06_md_to_html.py                # paper/论文.md → paper/论文.html
```

**顺序不可调换的关键依赖（由脚本读写路径确认）：**

1. `00` 与 `01` 是纯抓取步骤，产出 `data/raw/` 下的三张基础表；`02`、`03`、`05` 都要读 `stock_daily.csv.gz`、`index_000300.csv`、`stock_list.csv`，`03`、`04` 还要读 `industry_map.csv`，所以 `00`、`01` 必须最先跑（两者之间无相互依赖，但 `03` 需要 `industry_map.csv` 剔除金融股，故 `00` 应在 `03` 之前）。
2. `02` 必须在 `04`、`05` 之前：`04` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`、`event_study_placebo.csv`，`05` 读 `event_study_gpt4.csv`、`event_study_chatgpt.csv`。
3. `03` 必须在 `04`、`05` 之前：两者都读 `ai_exposure.csv`（且只保留 `status=="ok"` 的样本）。
4. `04` 与 `05` 之间无依赖，可互换；但 `05` 依赖 `02`+`03`，`04` 依赖 `02`+`03`+`00`。
5. `06` 最后跑，只读 `paper/论文.md`，与前面数据脚本无依赖，但需在论文正文定稿后执行。

**一句话总结**：`00 → 01 → 02 → 03 → 04 → 05 → 06`（其中 00/01 为抓取层，02/03 为中间产物层，04/05 为结果层，06 为排版层）。