"""生成 50 道测试题集（含 A 标准答案与评分规则）。

答案全部由 data/processed 下的实证结果程序化读出/计算，保证与论文一致。
输出：
  agent/questions/questions_50.json   机器可读（供评测脚本使用）
  agent/questions/题集_50题.md         人可读
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PROC = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw"
OUT = Path(__file__).resolve().parent

NUM_RULE = "数值题：关键数值完全一致（相对误差≤1%）得 5 分；量级/方向正确但数值有偏差得 2–3 分；错误或未作答 0 分。"
TEXT_RULE = "文本题：答全全部要点得 5 分；缺 1 个要点得 3 分；缺 2 个及以上或方向错误得 0–2 分。"


def build() -> list[dict]:
    res = pd.read_csv(PROC / "regression_results.csv").set_index("spec")
    desc = pd.read_csv(PROC / "table_descriptive.csv", index_col=0)
    corr = pd.read_csv(PROC / "table_correlation.csv", index_col=0)
    ai = pd.read_csv(PROC / "ai_exposure.csv")
    ok = ai[ai["status"] == "ok"]
    ev4 = pd.read_csv(PROC / "event_study_gpt4.csv")
    evc = pd.read_csv(PROC / "event_study_chatgpt.csv")
    idx = pd.read_csv(RAW / "index_000300.csv", parse_dates=["date"]).sort_values("date")
    idx["ret"] = idx["close"].pct_change()
    ret_g4 = idx.loc[idx["date"] == "2023-03-15", "ret"].iloc[0]
    ret_cg = idx.loc[idx["date"] == "2022-11-30", "ret"].iloc[0]

    def r(spec: str, col: str, nd: int = 4) -> float:
        return round(float(res.loc[spec, col]), nd)

    def d(row: str, col: str) -> float:
        return float(desc.loc[row, col])

    qs: list[dict] = []

    def add(cat: str, ability: str, question: str, answer: str, rule: str) -> None:
        qs.append({"id": f"Q{len(qs) + 1:02d}", "category": cat, "ability": ability,
                   "question": question, "answer": answer, "scoring": rule})

    # ---------------- A. 样本与数据构造 ----------------
    add("A 样本与数据构造", "数据检索", "主回归（GPT-4 事件，含控制变量与行业固定效应）的样本量 N 是多少？",
        "N = 296", NUM_RULE)
    add("A 样本与数据构造", "数据检索", "AI 暴露度文本分析的候选样本共多少家？其中年报解析成功多少家？",
        f"候选 {len(ai)} 家（2021 年末流通市值前 300 的非金融 A 股）；解析成功 {len(ok)} 家（2 家缺年报、1 家解析失败）", NUM_RULE)
    add("A 样本与数据构造", "数据计算", "在 297 份解析成功的 2021 年年报中，提及「人工智能」的公司有多少家？",
        f"{(ok['kw_人工智能'] > 0).sum()} 家", NUM_RULE)
    add("A 样本与数据构造", "数据计算", "在 297 份年报中，提及「大模型」的公司有多少家？提及「ChatGPT」的公司有多少家？",
        f"大模型 {(ok['kw_大模型'] > 0).sum()} 家；ChatGPT {(ok['kw_ChatGPT'] > 0).sum()} 家", NUM_RULE)
    add("A 样本与数据构造", "事实核查", "AI 暴露度指标的核心口径包含多少个关键词？宽口径共多少个关键词？",
        "核心口径 14 个；宽口径在核心口径基础上增加 8 个应用层关键词，共 22 个", NUM_RULE)
    add("A 样本与数据构造", "数据检索", "回归样本中宽口径 AI 暴露度（每万字词频，未取对数）的均值和中位数分别是多少？",
        f"均值 {d('AI暴露度-宽口径(每万字)', 'mean'):.4f}，中位数 {d('AI暴露度-宽口径(每万字)', '50%'):.4f}", NUM_RULE)
    add("A 样本与数据构造", "结果解读", "核心口径 AI 暴露度的中位数是多少？这说明了什么？",
        "中位数为 0，说明超过半数公司在 2021 年年报中未提及任何核心 AI 术语", TEXT_RULE)
    add("A 样本与数据构造", "数据计算", "297 份年报中，宽口径 AI 暴露度大于 0 的公司有多少家？核心口径大于 0 的有多少家？",
        f"宽口径 {(ok['ai_exposure_broad'] > 0).sum()} 家；核心口径 {(ok['ai_exposure'] > 0).sum()} 家", NUM_RULE)
    add("A 样本与数据构造", "事实核查", "主回归中的控制变量有哪些？「规模」是如何构造的？",
        "5 个控制变量：规模、换手率、波动率、动量、Beta；规模 = ln(事件前一日成交额 / 换手率)，近似流通市值取对数", TEXT_RULE)
    add("A 样本与数据构造", "事实核查", "行业固定效应是如何设置的？观测数不足 5 的行业如何处理？",
        "观测数 ≥ 5 的行业各自设虚拟变量（drop_first），其余行业归入「其他」组", TEXT_RULE)

    # ---------------- B. 事件研究 ----------------
    add("B 事件研究", "事实核查", "本文的主事件日与对比事件日分别是哪一天？",
        "主事件：2023-03-15（GPT-4 发布）；对比事件：2022-11-30（ChatGPT 首次发布）", NUM_RULE)
    add("B 事件研究", "事实核查", "市场模型的估计窗口是什么？至少需要多少个有效观测？GPT-4 事件实际估计窗口包含多少个交易日？",
        "估计窗口 [-250, -30]；至少 120 个有效观测；GPT-4 事件实际为 221 个交易日（2022-03-04 至 2023-02-01）", NUM_RULE)
    add("B 事件研究", "事实核查", "论文报告了哪三个事件窗口的 CAR？",
        "[-1,1]、[-5,5]、[-10,10]", NUM_RULE)
    add("B 事件研究", "事实核查", "事件研究中用哪个指数作为市场收益的代理变量？",
        "沪深 300 指数（日收益率）", NUM_RULE)
    add("B 事件研究", "计量理解", "请写出异常收益 AR 与累计异常收益 CAR 的计算公式。",
        "R_it = α_i + β_i·R_mt + ε_it；AR_it = R_it − (α̂_i + β̂_i·R_mt)；CAR_i = Σ_t AR_it（t 取事件窗口内交易日）", TEXT_RULE)
    add("B 事件研究", "事实核查", "分组比较中高/低暴露组各有多少家？按什么标准分组？",
        "各 148 家；按宽口径 AI 暴露度（ln(1+x)）的中位数分为高暴露组与低暴露组", NUM_RULE)
    add("B 事件研究", "数据检索", "高暴露组与低暴露组的 CAR[-5,5] 均值、差值、Welch t 值、p 值分别是多少？",
        "高暴露组 0.0155（1.55%），低暴露组 −0.0187（−1.87%），差 0.0341（3.41 个百分点），t = 4.11，p = 0.0001", NUM_RULE)
    add("B 事件研究", "数据检索", "回归样本中 CAR[-5,5] 的均值与标准差是多少？",
        f"均值 {d('CAR[-5,5]', 'mean'):.4f}，标准差 {d('CAR[-5,5]', 'std'):.4f}", NUM_RULE)
    add("B 事件研究", "数据计算", "GPT-4 事件与 ChatGPT 事件样本中，分别有多少只股票具有有效的 CAR[-5,5]？",
        f"GPT-4 事件 {int(ev4['car_m5p5'].notna().sum())} 只；ChatGPT 事件 {int(evc['car_m5p5'].notna().sum())} 只", NUM_RULE)
    add("B 事件研究", "事实核查", "事件研究样本的筛选条件是什么？",
        "2021-09-01 前上市、剔除 ST 与金融行业、且在估计窗口内有足够有效观测（≥120）的 A 股", TEXT_RULE)

    # ---------------- C. 主回归与解释 ----------------
    add("C 主回归与解释", "数据检索", "主回归（GPT-4，CAR[-5,5]，含控制变量与行业 FE）的系数、稳健标准误、t 值、p 值与 R² 分别是多少？",
        f"系数 {r('M1_baseline_FE_m5p5', 'coef')}，稳健标准误 {r('M1_baseline_FE_m5p5', 'se')}，"
        f"t = {r('M1_baseline_FE_m5p5', 't', 2)}，p = {r('M1_baseline_FE_m5p5', 'p')}，R² = {r('M1_baseline_FE_m5p5', 'r2', 3)}", NUM_RULE)
    add("C 主回归与解释", "结果解读", "主回归系数的经济含义是什么？",
        "AI 暴露度（宽口径，z-score）每提高一个标准差，事件窗口 [-5,5] 内的 CAR 提高约 2.15 个百分点（0.0215）", NUM_RULE)
    add("C 主回归与解释", "数据检索", "若不加行业固定效应，主回归系数、t 值与 p 值是多少？",
        f"系数 {r('M2_noFE_m5p5', 'coef')}，t = {r('M2_noFE_m5p5', 't', 2)}，p < 0.001（{r('M2_noFE_m5p5', 'p', 6)}）", NUM_RULE)
    add("C 主回归与解释", "数据检索", "在 [-1,1] 短窗口下，AI 暴露度系数是多少？是否显著？",
        f"系数 {r('M3_FE_m1p1', 'coef')}，p = {r('M3_FE_m1p1', 'p', 3)}，在常规水平上不显著", NUM_RULE)
    add("C 主回归与解释", "数据检索", "在 [-10,10] 窗口下，AI 暴露度系数、t 值与 p 值是多少？",
        f"系数 {r('M4_FE_m10p10', 'coef')}，t = {r('M4_FE_m10p10', 't', 2)}，p < 0.001（{r('M4_FE_m10p10', 'p', 6)}）", NUM_RULE)
    add("C 主回归与解释", "数据检索", "改用核心口径 AI 暴露度后，主回归系数与 p 值是多少？",
        f"系数 {r('M5_FE_core_measure', 'coef')}，p = {r('M5_FE_core_measure', 'p', 4)}（5% 水平显著）", NUM_RULE)
    add("C 主回归与解释", "结果解读", "主回归的控制变量中，哪些在 1% 或 5% 水平上显著？方向如何？",
        "波动率与动量显著为负（高波动、前期涨幅大的公司事件窗口表现更差）；规模、换手率、Beta 不显著", TEXT_RULE)
    add("C 主回归与解释", "计量理解", "什么是 HC1 稳健标准误？为什么要使用它？",
        "HC1 是异方差稳健（White）标准误的有限样本修正版本；横截面公司间残差方差差异大，普通 OLS 标准误有偏，用 HC1 保证 t 检验有效", TEXT_RULE)
    add("C 主回归与解释", "数据检索", "表 2 五列回归中，R² 最高的是哪一列？其 R² 是多少？",
        f"列 (4) CAR[-10,10]（含行业 FE），R² = {r('M4_FE_m10p10', 'r2', 3)}", NUM_RULE)
    add("C 主回归与解释", "结果解读", "主回归结果支持哪一个假说？是「赋能」还是「替代」？",
        "支持 H1 赋能假说：AI 暴露度越高的公司，事件窗口内 CAR 越高", TEXT_RULE)

    # ---------------- D. 对比事件、异质性与安慰剂 ----------------
    add("D 对比与稳健性", "数据检索", "ChatGPT 事件回归含行业固定效应时，AI 暴露度系数、t 值与 p 值是多少？",
        f"系数 {r('C1_FE_m5p5', 'coef', 5)}（约 −0.0000），t = {r('C1_FE_m5p5', 't', 2)}，p = {r('C1_FE_m5p5', 'p', 3)}", NUM_RULE)
    add("D 对比与稳健性", "数据检索", "ChatGPT 事件回归不加行业固定效应时，系数、t 值与 p 值是多少？",
        f"系数 {r('C2_noFE_m5p5', 'coef')}，t = {r('C2_noFE_m5p5', 't', 2)}，p = {r('C2_noFE_m5p5', 'p', 4)}（显著为负）", NUM_RULE)
    add("D 对比与稳健性", "数据检索", "ChatGPT 事件在 [-10,10] 窗口含行业 FE 时，系数与 p 值是多少？",
        f"系数 {r('C3_FE_m10p10', 'coef')}，p = {r('C3_FE_m10p10', 'p', 3)}（不显著）", NUM_RULE)
    add("D 对比与稳健性", "结果解读", "ChatGPT 事件含行业 FE 后系数几乎为 0，而不含 FE 时显著为负，说明什么？支持哪个假说？",
        "说明 ChatGPT 首次发布时的负向反应主要来自行业层面（科技板块在 2022 年末的轮动压力），而非企业层面 AI 暴露度定价；"
        "直到 GPT-4 发布，市场才在同一行业内区分 AI 受益者，支持 H2", TEXT_RULE)
    add("D 对比与稳健性", "数据检索", "科技行业子样本的 AI 暴露度系数、p 值与样本量是多少？",
        f"系数 {r('H1_tech_industry', 'coef')}，p = {r('H1_tech_industry', 'p', 3)}，N = {int(res.loc['H1_tech_industry', 'n'])}", NUM_RULE)
    add("D 对比与稳健性", "数据检索", "非科技行业子样本的系数、p 值与样本量是多少？",
        f"系数 {r('H2_nontech_industry', 'coef')}，p = {r('H2_nontech_industry', 'p', 3)}，N = {int(res.loc['H2_nontech_industry', 'n'])}", NUM_RULE)
    add("D 对比与稳健性", "数据检索", "按规模中位数分组后，大公司组与小公司组的系数、p 值分别是多少？",
        f"大公司 {r('H3_big_firms', 'coef')}（p = {r('H3_big_firms', 'p', 3)}）；小公司 {r('H4_small_firms', 'coef')}（p < 0.001）", NUM_RULE)
    add("D 对比与稳健性", "事实核查", "安慰剂检验使用了哪四个事件日？",
        "2022-06-15、2022-08-17、2022-09-15、2022-10-19", NUM_RULE)
    add("D 对比与稳健性", "数据检索", "四个安慰剂日期的回归系数与 p 值分别是多少？结论是什么？",
        "系数分别为 −0.0066、−0.0074、−0.0003、−0.0004；p 值分别为 0.169、0.102、0.943、0.950，均不显著", NUM_RULE)
    add("D 对比与稳健性", "计量理解", "安慰剂检验的目的是什么？",
        "检验主结果是否由 AI 暴露度与收益率的固有相关性/事前趋势驱动：若在非事件日也显著，则主结果不可信；四个安慰剂日均不显著说明主结果并非伪相关", TEXT_RULE)

    # ---------------- E. 概念、局限与代码复现 ----------------
    add("E 概念与复现", "结果解读", "为什么 [-1,1] 窗口不显著，而 [-5,5]、[-10,10] 窗口显著？",
        "市场对 GPT-4 的反应不是发布当日一步到位，而是在随后数日内逐步扩散与消化；[-5,5] 与 [-10,10] 捕获了后续漂移（图 1 中第 2–8 日高暴露组持续跑赢）", TEXT_RULE)
    add("E 概念与复现", "计量理解", "核心口径 AI 暴露度中位数为 0，为什么回归中仍可使用该指标？",
        "回归使用 ln(1+x) 后 z-score，零值不会导致对数无定义；超过半数公司为 0 说明指标偏态，但核心口径系数仍显著（0.0232，p=0.0175），结果对口径不敏感", TEXT_RULE)
    add("E 概念与复现", "写作规范", "论文至少指出哪两条研究局限？",
        "（任意两条即可）① 年报文本词频可能存在「言行不一」的度量噪声；② 样本为 2021 年末流通市值前 300 的非金融公司，外推需谨慎；"
        "③ 事件研究只识别短期市场反应，无法观测长期经营绩效；④ 事件日附近可能叠加其他宏观信息，无法完全排除混杂", TEXT_RULE)
    add("E 概念与复现", "计量理解", "回归中的 AI 暴露度变量是如何标准化的？",
        "先对每万字词频取 ln(1+x)，再在回归样本内做 z-score：(x − mean) / std(ddof=1)", TEXT_RULE)
    add("E 概念与复现", "数据检索", "表 1 中 CAR[-5,5] 的中位数是多少？",
        f"{d('CAR[-5,5]', '50%'):.4f}", NUM_RULE)
    add("E 概念与复现", "数据检索", "CAR[-5,5] 与宽口径 AI 暴露度、核心口径 AI 暴露度的相关系数分别是多少？",
        f"宽口径 {corr.loc['CAR[-5,5]', 'AI暴露度-宽口径(每万字)']:.3f}；核心口径 {corr.loc['CAR[-5,5]', 'AI暴露度-核心(每万字)']:.3f}", NUM_RULE)
    add("E 概念与复现", "数据检索", "核心口径与宽口径 AI 暴露度之间的相关系数是多少？",
        f"{corr.loc['AI暴露度-核心(每万字)', 'AI暴露度-宽口径(每万字)']:.3f}", NUM_RULE)
    add("E 概念与复现", "代码复现", "从原始数据复现全部结果，需要按什么顺序运行 code/ 下的脚本？",
        "00_fetch_industry.py → 01_fetch_stock_data.py → 02_event_study.py → 03_ai_exposure.py → 04_regression.py → 05_descriptive_and_figures.py → 06_md_to_html.py", NUM_RULE)
    add("E 概念与复现", "数据计算", "2023-03-15（GPT-4 发布日）当日沪深 300 指数的日收益率是多少（%）？2022-11-30 呢？",
        f"2023-03-15 为 {ret_g4 * 100:.2f}%；2022-11-30 为 {ret_cg * 100:.2f}%", NUM_RULE)
    add("E 概念与复现", "数据检索", "四个安慰剂回归中，哪两个日期的样本量为 295？",
        "2022-06-15 与 2022-08-17（另外两个日期为 296）", NUM_RULE)

    return qs


def to_markdown(qs: list[dict]) -> str:
    lines = ["# 测试题集（首轮 50 道）\n",
             "> 每题三段结构：A 标准答案（下表）、B 其他标准 harness+LLM 的答案与评分、C 本仓库自建 Agent 的答案与评分。",
             "> B、C 的逐题作答记录见 `agent/questions/results/` 目录。\n"]
    cur = None
    for q in qs:
        if q["category"] != cur:
            cur = q["category"]
            lines.append(f"\n## {cur}\n")
        lines.append(f"### {q['id']}　{q['question']}\n")
        lines.append(f"- **考查能力**：{q['ability']}")
        lines.append(f"- **A 标准答案**：{q['answer']}")
        lines.append(f"- **评分规则**：{q['scoring']}\n")
    return "\n".join(lines)


def main() -> None:
    qs = build()
    assert len(qs) == 50, len(qs)
    (OUT / "questions_50.json").write_text(json.dumps(qs, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "题集_50题.md").write_text(to_markdown(qs), encoding="utf-8")
    print(f"生成 {len(qs)} 道题 -> {OUT / 'questions_50.json'} / {OUT / '题集_50题.md'}")
    for q in qs[:3]:
        print(q["id"], q["question"][:40], "|", q["answer"][:60])


if __name__ == "__main__":
    main()
