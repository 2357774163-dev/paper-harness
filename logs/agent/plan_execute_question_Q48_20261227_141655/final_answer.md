**复现顺序（code/ 下主流程脚本）：**

1. `00_fetch_industry.py` — 抓取行业映射 → `data/raw/industry_map.csv`
2. `01_fetch_stock_data.py` — 抓取个股行情与沪深300指数 → `stock_list.csv`、`stock_daily.csv.gz`、`index_000300.csv`
3. `02_event_study.py` — 事件研究（市场模型 AR/CAR）→ `event_study_{chatgpt,gpt4,placebo}.csv`
4. `03_ai_exposure.py` — 年报文本 + 行业映射 → `ai_exposure.csv`
5. `04_regression.py` — 主回归 → `regression_results.csv`、`regression_summary.txt`
6. `05_descriptive_and_figures.py` — 描述统计、相关系数、AR 路径与图表
7. `06_md_to_html.py` — 论文 Markdown 转 HTML

**依赖要点：**
- 00 与 01 相互独立，可并行/互换；但 02 依赖 01，03 依赖 00。
- 04 依赖 02 与 03；05 依赖 04（及 02 的 AR 路径）；06 仅依赖 `paper/论文.md`，可最后执行。
- 00/01 为联网抓取，若已有 `data/raw/` 原始数据可跳过，直接从 02 开始。
- `step2_*`、`step3_*`、`step4_verify_main_reg.py` 为口径校验脚本，不产出论文主结果，无需纳入复现顺序。

**关键数字核对：**
- 主流程脚本数：7 个（00–06），与步骤记录一致。
- 非主流程校验脚本：5 个（step2_count_valid_car、step2_verify_broad_exposure、step3_broad_exposure_stats、step3_sample_screen、step4_verify_main_reg），与记录一致。
- 事件日：2022-11-30、2023-03-15 及 4 个安慰剂日；估计窗 [-250,-30]、最少 120 个交易日；有效 CAR 门槛 m1p1≥3、m5p5≥9、m10p10≥16 —— 均与步骤记录一致。

以上数字均来自步骤记录，未作额外推断。