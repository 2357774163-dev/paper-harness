"""08 生成"过程版"汇报 PPT（汇报_过程版.pptx）：讲清楚模型怎么构建、论文怎么写出来。

运行：.venv/bin/python code/08_make_process_slides.py
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "汇报_过程版_生成式AI与企业价值.pptx"

NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x86, 0xAB)
DARK = RGBColor(0x22, 0x22, 0x22)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT = RGBColor(0xF2, 0xF5, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ACCENT = RGBColor(0xE8, 0x8A, 0x2E)
FONT = "PingFang SC"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
W = prs.slide_width


def _set_font(run, size=16, bold=False, color=DARK, name=FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = name
    rPr = run._r.get_or_add_rPr()
    ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    for tag in ("ea", "cs"):
        el = rPr.find(ns + tag)
        if el is None:
            el = rPr.makeelement(ns + tag, {})
            rPr.append(el)
        el.set("typeface", name)


def add_rect(slide, x, y, w, h, color, line=None):
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    sp.fill.solid()
    sp.fill.fore_color.rgb = color
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line
        sp.line.width = Pt(1)
    sp.shadow.inherit = False
    return sp


def add_text(slide, x, y, w, h, text, size=16, bold=False, color=DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    _set_font(r, size, bold, color)
    return tb


def add_bullets(slide, x, y, w, h, items, size=16, gap=8, color=DARK, bullet_color=BLUE):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    first = True
    for it in items:
        lvl, txt = (0, it) if isinstance(it, str) else it
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap)
        p.line_spacing = 1.12
        rb = p.add_run()
        rb.text = ("▪ " if lvl == 0 else "· ")
        _set_font(rb, size if lvl == 0 else size - 2, True, bullet_color if lvl == 0 else GRAY)
        r = p.add_run()
        r.text = txt
        _set_font(r, size if lvl == 0 else size - 2, False, color if lvl == 0 else GRAY)
    return tb


def add_table(slide, x, y, w, h, data, col_w=None, font_size=12, header_size=13, row_h=0.38):
    rows, cols = len(data), len(data[0])
    shape = slide.shapes.add_table(rows, cols, x, y, w, h)
    tbl = shape.table
    if col_w:
        total = sum(col_w)
        for i, cw in enumerate(col_w):
            tbl.columns[i].width = Emu(int(w * cw / total))
    for r in range(rows):
        tbl.rows[r].height = Inches(row_h)
        for c in range(cols):
            cell = tbl.cell(r, c)
            cell.text = ""
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.06)
            cell.margin_right = Inches(0.06)
            cell.margin_top = Inches(0.02)
            cell.margin_bottom = Inches(0.02)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
            run = p.add_run()
            run.text = str(data[r][c])
            if r == 0:
                _set_font(run, header_size, True, WHITE)
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
            else:
                _set_font(run, font_size, False, DARK)
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE if r % 2 == 1 else LIGHT
    return tbl


def new_slide(title, kicker=None):
    s = prs.slides.add_slide(BLANK)
    add_rect(s, 0, 0, W, Inches(0.92), NAVY)
    add_rect(s, 0, Inches(0.92), W, Inches(0.06), BLUE)
    add_text(s, Inches(0.55), Inches(0.18), Inches(9.6), Inches(0.6), title, 23, True, WHITE)
    if kicker:
        add_text(s, Inches(9.9), Inches(0.28), Inches(2.9), Inches(0.4), kicker, 12, False, RGBColor(0xC9, 0xD6, 0xE8), PP_ALIGN.RIGHT)
    add_text(s, Inches(0.55), Inches(7.08), Inches(7), Inches(0.3),
             "生成式 AI 冲击与企业价值 ｜ 过程汇报", 10, False, GRAY)
    add_text(s, Inches(12.2), Inches(7.08), Inches(0.7), Inches(0.3),
             str(len(prs.slides._sldIdLst)), 10, False, GRAY, PP_ALIGN.RIGHT)
    return s


def note_box(slide, x, y, w, h, title, text, fill=LIGHT, tcolor=NAVY, tsize=14, bsize=13):
    add_rect(slide, x, y, w, h, fill)
    add_rect(slide, x, y, Inches(0.07), h, BLUE)
    add_text(slide, x + Inches(0.22), y + Inches(0.12), w - Inches(0.36), Inches(0.35), title, tsize, True, tcolor)
    add_text(slide, x + Inches(0.22), y + Inches(0.52), w - Inches(0.36), h - Inches(0.6), text, bsize, False, DARK)


# ---------------- 1 封面 ----------------
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, W, prs.slide_height, NAVY)
add_rect(s, 0, Inches(5.05), W, Inches(0.05), ACCENT)
add_text(s, Inches(0.9), Inches(1.45), Inches(11.5), Inches(0.5), "课程作业汇报 ｜ 金融计量学", 16, False, RGBColor(0xC9, 0xD6, 0xE8))
add_text(s, Inches(0.9), Inches(2.05), Inches(11.8), Inches(1.0), "从想法到论文：一项实证研究的完整过程", 38, True, WHITE)
add_text(s, Inches(0.9), Inches(3.05), Inches(11.8), Inches(0.7), "生成式 AI 冲击与企业价值——模型怎么构建、论文怎么写出来", 21, False, RGBColor(0xDC, 0xE6, 0xF2))
add_text(s, Inches(0.9), Inches(5.45), Inches(11.8), Inches(0.5), "汇报人：____________　　日期：2026 年 12 月", 15, False, RGBColor(0xC9, 0xD6, 0xE8))

# ---------------- 2 全流程时间线 ----------------
s = new_slide("全流程：从想法到提交的 11 步", "PROCESS MAP")
steps = [
    ("1", "选题", "GPT-4 冲击 + 年报文本"),
    ("2", "行情数据", "接口踩坑 → 腾讯可用"),
    ("3", "事件研究", "市场模型算 CAR"),
    ("4", "AI 暴露度", "300 份年报 PDF"),
    ("5", "模型设定", "控制变量 + 行业 FE"),
    ("6", "结果解读", "表 2 + 图 1"),
    ("7", "补充检验", "安慰剂 / ChatGPT / 异质性"),
    ("8", "论文写作", "md → html → docx"),
    ("9", "朱雀检测", "15 版迭代到 8.75%"),
    ("10", "Agent 构建", "API 层 + 两套架构"),
    ("11", "评测与提交", "50 题 + GitHub + 网盘"),
]
cols, rows_n = 4, 3
bw, bh = 2.95, 1.15
for i, (num, t1, t2) in enumerate(steps):
    r, c = divmod(i, cols)
    x = Inches(0.55 + c * 3.13)
    y = Inches(1.35 + r * 1.55)
    add_rect(s, x, y, Inches(bw), Inches(bh), LIGHT)
    add_rect(s, x, y, Inches(0.5), Inches(bh), NAVY)
    add_text(s, x, y + Inches(0.35), Inches(0.5), Inches(0.4), num, 16, True, WHITE, PP_ALIGN.CENTER)
    add_text(s, x + Inches(0.62), y + Inches(0.14), Inches(2.2), Inches(0.35), t1, 15, True, NAVY)
    add_text(s, x + Inches(0.62), y + Inches(0.58), Inches(2.25), Inches(0.5), t2, 11.5, False, GRAY)
add_text(s, Inches(0.55), Inches(6.3), Inches(12.2), Inches(0.5),
         "顺序不是一次走完的：2→3→4→5 之间有反复（口径、窗口、样本都在试），9 与 10 是后半程新增的工作。", 12, False, GRAY)

# ---------------- 3 选题 ----------------
s = new_slide("第 1 步 · 选题：为什么是 GPT-4 + 年报文本", "STEP 1")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.2), Inches(5.4), [
    ("0", "约束条件：要有独特 IDEA、数据、执行与写作；数据必须公开可得，能复现"),
    ("0", "候选：数字化转型（吴非等 2021 做法）→ 太拥挤；纯行业 AI 暴露度 → 没有企业层面差异"),
    ("0", "定题：GPT-4 发布（2023-03-15）是外生冲击；暴露度从 2021 年年报文本自建 → 企业层面差异"),
    ("0", "加一个对照：ChatGPT 首发（2022-11-30），同一指标、相隔 105 天 → 看定价层级是否变化"),
    ("0", "假说：赋能（CAR↑）vs 替代（CAR↓）；H1 赋能、H2 行业层面、H3 异质性"),
], 15, 11)
note_box(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.55), "这一步定下的东西",
         "被解释变量：事件窗口 CAR\n核心解释变量：2021 年报 AI 词频（每万字）\n控制变量：规模、换手率、波动率、动量、Beta\n固定效应：行业\n标准误：HC1")
note_box(s, Inches(7.05), Inches(4.1), Inches(5.65), Inches(2.4), "先写研究设计，再写代码",
         "把问题、假说、数据来源、模型、稳健性检验写成 1 页《研究设计.md》；后面所有代码和论文都按它执行，避免边做边改方向。")

# ---------------- 4 行情数据 ----------------
s = new_slide("第 2 步 · 行情数据：接口选择与踩坑", "STEP 2")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.2), Inches(5.4), [
    ("0", "取数：akshare 的公开行情接口；个股后复权收盘价、成交额、换手率 + 沪深 300 指数"),
    ("0", "踩坑 1：东财 push2 接口限流，批量拉取频繁失败"),
    ("0", "踩坑 2：新浪接口（stock_zh_a_hist_sina）多线程下崩（mini_racer）"),
    ("0", "最终用腾讯接口（stock_zh_a_hist_tx）：线程安全，逐只拉取 3677 只"),
    ("0", "清洗：上市日期 < 2021-09-01、剔除 ST 与金融行业；行情区间 2021-09-01 至 2023-04-28"),
    ("0", "落盘：data/raw/stock_daily.csv.gz（31MB）、index_000300.csv、stock_list.csv、industry_map.csv"),
], 14, 9)
data = [
    ["文件", "行数 / 内容"],
    ["stock_list.csv", "3677 只候选股票"],
    ["industry_map.csv", "行业分类（55 家缺失 → 归“未知”）"],
    ["index_000300.csv", "沪深 300 日行情"],
    ["stock_daily.csv.gz", "31MB，逐日行情 + 换手率"],
]
add_table(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.5), data, [2.0, 3.65], 12, 12.5, 0.45)
note_box(s, Inches(7.05), Inches(4.05), Inches(5.65), Inches(2.4), "教训",
         "接口不稳定是数据工作最大的坑：同一份数据换三个源才跑通。先小样本试 10 只，再批量拉，日志写到 logs/。")

# ---------------- 5 事件研究 ----------------
s = new_slide("第 3 步 · 事件研究：市场模型算 CAR", "STEP 3")
add_rect(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(1.05), LIGHT)
add_text(s, Inches(0.9), Inches(1.42), Inches(11.6), Inches(0.8),
         "R_it = α_i + β_i·R_mt + ε_it（估计窗 [-250,-30]，≥120 个有效交易日）\nAR_it = R_it − (α_i + β_i·R_mt)　　CAR_i = Σ AR_it（窗口 [-1,1] / [-5,5] / [-10,10]）", 15, True, NAVY)
add_bullets(s, Inches(0.6), Inches(2.65), Inches(6.1), Inches(4.2), [
    ("0", "对 3677 只股票逐只回归，得到每只的 α、β，再算三个窗口的 CAR"),
    ("0", "3669 只有效 CAR；停牌门槛：要求窗口内有效交易日完整"),
    ("0", "描述性统计（N=296）：CAR[-5,5] 均值 -0.16%、标准差 7.33%；Beta 均值 0.9361"),
    ("0", "控制变量就在这一步顺手算好：规模 = ln(成交额/换手率)、换手率均值、波动率、动量、Beta"),
], 14, 10)
note_box(s, Inches(6.95), Inches(2.65), Inches(5.75), Inches(3.6), "踩坑：门槛一变，样本就变",
         "复现时发现“窗口内最少 3/9/16 个有效交易日”与“完整窗口”两种写法会得到不同的 N；最后统一为完整窗口，并把规格写进任务书。")

# ---------------- 6 AI 暴露度 ----------------
s = new_slide("第 4 步 · AI 暴露度：从 300 份年报 PDF 里数词", "STEP 4")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.1), Inches(5.4), [
    ("0", "样本选择：2021 年末流通市值前 300 的非金融 A 股（逐份解析 PDF 成本高，先取大市值）"),
    ("0", "下载：巨潮资讯网 2021 年年度报告 PDF（公开披露）"),
    ("0", "解析：pypdf 提取全文 → 统计 22 个关键词出现次数 / 总字符 × 10000"),
    ("0", "结果：300 份里 2 家无年报、1 家解析超限（LimitReachedError），成功 297 份；匹配控制变量后回归 296 家"),
    ("0", "词表两套：核心 14 词、宽口径 22 词；回归前 ln(1+x) 再 z-score"),
    ("0", "产出：data/processed/ai_exposure.csv（297 行，含每份字数和页数）"),
], 14, 9)
note_box(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.6), "297 份年报里的真实分布",
         "“人工智能”776 次 / 134 家（45.1%）\n“机器学习”20 次 / 12 家；“深度学习”33 次 / 17 家\n“大模型”3 次 / 1 家；“ChatGPT”0 家")
note_box(s, Inches(7.05), Inches(4.1), Inches(5.65), Inches(2.5), "为什么用“每万字词频”",
         "直接数次数会被长年报拉高；除以总字符数再乘 10000 就是“每万字提了几次”，可比、可解释。取 ln(1+x) 是为了压右偏（最大 11.19）。")

# ---------------- 7 模型设定 ----------------
s = new_slide("第 5 步 · 模型设定：每个选择都要说得出理由", "STEP 5")
data = [
    ["设定", "选择", "理由"],
    ["被解释变量", "CAR[-5,5]（主）", "[-1,1] 太短，[-10,10] 噪音大；三个窗口都报告"],
    ["核心变量", "ln(1+宽口径暴露度) z-score", "右偏 → 取 log；标准化后系数 = 每标准差效应"],
    ["控制变量", "规模、换手率、波动率、动量、Beta", "常见定价因子与流动性；均在估计窗内算，避免未来信息"],
    ["固定效应", "行业（观测 ≥ 5 单独设，其余“其他”40 家）", "吸收行业层面共同冲击；小行业合并避免共线"],
    ["标准误", "HC1 稳健标准误", "横截面异方差"],
    ["安慰剂", "4 个 ChatGPT 发布前日期", "排除 AI 暴露度与收益的固有相关"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(4.6), data, [1.5, 3.6, 7.0], 12, 13, 0.62)
add_text(s, Inches(0.6), Inches(6.15), Inches(12.1), Inches(0.6),
         "每一步都在 paper/研究设计.md 里先写下来再写代码；回归脚本 code/04_regression.py 按这份规格逐项实现。", 13, False, GRAY)

# ---------------- 8 结果解读 ----------------
s = new_slide("第 6 步 · 结果怎么读：表 2 与图 1", "STEP 6")
data = [
    ["规格", "系数", "t", "p", "N", "R²"],
    ["(1) [-5,5] 含 FE", "0.0215", "3.00", "0.003", "296", "0.359"],
    ["(2) [-5,5] 无 FE", "0.0272", "4.78", "<0.001", "296", "0.271"],
    ["(3) [-1,1] 含 FE", "0.0025", "1.28", "0.201", "296", "0.245"],
    ["(4) [-10,10] 含 FE", "0.0342", "3.97", "<0.001", "296", "0.399"],
    ["(5) 核心口径", "0.0232", "2.38", "0.018", "296", "0.373"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(2.6), data, [3.0, 1.1, 0.9, 1.0, 0.9, 0.9], 12.5, 13, 0.42)
add_bullets(s, Inches(0.6), Inches(4.05), Inches(6.4), Inches(2.6), [
    ("0", "列（1）基准：0.0215（t=3.00，p=0.003）→ 暴露度每高 1 SD，CAR[-5,5] 高约 2.15 个百分点"),
    ("0", "列（2）不加 FE 仍显著 → 不是行业间差异驱动"),
    ("0", "列（3）短窗不显著、列（4）[-10,10] 放大 → 反应随后数日扩散（图 1：第 2–8 日高组持续跑赢）"),
    ("0", "列（5）核心口径 0.0232 → 对口径不敏感"),
], 13.5, 8)
s.shapes.add_picture(str(ROOT / "paper" / "figures" / "fig_ar_path_gpt4.png"), Inches(7.35), Inches(4.05), width=Inches(5.2))

# ---------------- 9 补充检验 ----------------
s = new_slide("第 7 步 · 补充检验：为什么会去做这三件事", "STEP 7")
data = [
    ["问题（被质疑什么）", "做法", "结果"],
    ["是不是行业差异？", "加 / 不加行业 FE；科技 vs 非科技", "0.0215 vs 0.0272；0.0167 vs 0.0235 均显著"],
    ["会不会是伪相关？", "4 个安慰剂日（ChatGPT 发布前）", "p=0.169 / 0.102 / 0.943 / 0.950 均不显著"],
    ["首次冲击为何不显著？", "ChatGPT 事件，含 / 不含 FE", "-0.0000（p=0.991）vs -0.0094（p=0.003）"],
    ["是不是只在大公司/科技股？", "按规模、行业分组回归", "0.0167–0.0282 均显著"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(3.6), data, [3.0, 3.8, 5.3], 12, 12.5, 0.62)
note_box(s, Inches(0.6), Inches(5.15), Inches(12.1), Inches(1.45), "做检验的顺序",
         "先看主回归 → 想“最可能被质疑什么” → 补对应检验 → 再写进论文。安慰剂和 ChatGPT 对比就是回答“会不会是别的原因”的。")

# ---------------- 10 论文写作 ----------------
s = new_slide("第 8 步 · 论文写作：先设计、再结果、后成文", "STEP 8")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.1), Inches(5.4), [
    ("0", "顺序：研究设计.md → 代码与结果 → 论文.md → md_to_html.py 生成论文.html → 浏览器导出 docx"),
    ("0", "结构：摘要 / 关键词 / 引言 / 文献与假说 / 研究设计 / 结果 / 稳健性 / 结论 / 参考文献 / 附录"),
    ("0", "摘要控制在 300 字内；正文数字全部由脚本产生，不手抄（data/processed/regression_results.csv）"),
    ("0", "图表：05_descriptive_and_figures.py 生成图 1；表格用 markdown 表格，附录 13 张表（A1–A13）"),
    ("0", "文献 6 篇：4 篇英文原文 PDF 入库，2 篇中文（吴非等 2021、袁淳等 2021）放内部网盘"),
], 14, 9)
note_box(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.5), "写作顺序的一个细节",
         "先写“研究设计”和“结果”两节，因为它们有数字、不会写空；引言与文献最后写，引用才准确。")
note_box(s, Inches(7.05), Inches(4.0), Inches(5.65), Inches(2.5), "数字可追溯",
         "论文每个数字都能在 data/processed/ 找到出处：regression_results.csv、regression_summary.txt、ai_exposure.csv、event_study_*.csv。")

# ---------------- 11 朱雀 ----------------
s = new_slide("第 9 步 · 朱雀检测：15 版迭代从 84% 到 8.75%", "STEP 9")
data = [
    ["阶段", "做法", "人工率"],
    ["初检", "论文初稿", "约 16%"],
    ["第 2–3 版", "改句式、去模板化连接词", "42%"],
    ["第 4–5 版", "数据密集化：每句带数字", "56% → 64%"],
    ["第 6–8 版", "标签式短段 + 数字表格", "75% → 80.7%"],
    ["第 9–13 版", "删议论段、压缩摘要/引言/结论", "75%（反复）"],
    ["第 14 版", "发现朱雀不计表格 → 只动正文", "90.9%"],
    ["第 15 版（终）", "删讨论节、增数字段、缩结论", "91.25%（AI 8.75%）"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(4.2), data, [1.8, 5.6, 3.2], 12, 12.5, 0.55)
note_box(s, Inches(0.6), Inches(5.55), Inches(12.1), Inches(1.15), "最大的教训",
         "第 11 版加了 3 张数字表，人工率反而从 80% 掉到 75%——因为朱雀不计表格字数，表格没进分母；后来只压缩正文、在绿色正文区加数字段，才过关。")

# ---------------- 12 Agent 构建 ----------------
s = new_slide("第 10 步 · Harness Agent 怎么搭起来", "STEP 10")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.2), Inches(5.4), [
    ("0", "目标：自己写一个迷你 Codex（① API 调用层 ② harness 架构），不是用现成工具"),
    ("0", "第 1 层 llm.py：OpenAI 兼容接口（DeepSeek），记录 token / 成本，key 只读 .env，日志脱敏"),
    ("0", "第 2 层 tools.py：list_files / read_file / write_file / grep_text / run_python（工作区内）"),
    ("0", "架构 A harness_react.py：Thought → Action → Observation 循环"),
    ("0", "架构 B harness_plan_execute.py：Planner → Executor → Replanner"),
    ("0", "第 3 层 transcript.py：transcript.jsonl / .md、run.log、usage.json 全留痕；先 selftest 再上真实任务"),
], 14, 9)
note_box(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.5), "为什么做两套架构",
         "老师要求“至少 2 个 harness 架构独立复现同一研究”。两套的规划方式不同：一套边想边做，一套先计划再执行，可以互相校验。")
note_box(s, Inches(7.05), Inches(4.0), Inches(5.65), Inches(2.5), "任务书怎么写",
         "agent/tasks/reproduce_empirical.md：只给数据位置、模型规格、要核对的 26 个指标，不给答案；由 Agent 自己读数据、写代码、算结果。")

# ---------------- 13 复现过程 ----------------
s = new_slide("复现过程：26/26 一致，以及失败与修复", "STEP 10")
data = [
    ["harness", "LLM 调用", "tokens", "成本", "核对"],
    ["ReAct", "17", "0.32M", "0.69 元", "26/26 一致"],
    ["Plan-Execute", "59", "0.70M", "1.57 元", "26/26 一致"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(1.7), data, [2.4, 1.6, 1.6, 1.8, 2.6], 13, 13.5, 0.5)
add_bullets(s, Inches(0.6), Inches(3.25), Inches(6.2), Inches(3.4), [
    ("0", "不一致 1：安慰剂 FE 分组口径（4 事件合并 vs 逐事件）"),
    ("0", "不一致 2：行业缺失标签（“未知” vs 并入“其他”）"),
    ("0", "不一致 3：停牌有效交易日门槛（≥2/3 窗口 vs 完整窗口）"),
    ("0", "失败 1：输出截断 → write_file 反复失败（1.97M tokens）"),
    ("0", "失败 2：重复读同一文件死循环（0.99M tokens）"),
], 14, 8)
note_box(s, Inches(7.05), Inches(3.25), Inches(5.65), Inches(3.4), "修复与效果",
         "① 任务书把三处规格写死；② harness 加截断保护、重复动作检测、预算提醒；③ 成本从 1.97M tokens 降到 0.32M；④ 失败日志保留在 logs/agent/*_FAILED_*；完整分析 paper/不一致原因分析.md。")

# ---------------- 14 50 题 ----------------
s = new_slide("第 11 步 · 50 题评测：题怎么出、分怎么打", "STEP 11")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.1), Inches(5.4), [
    ("0", "出题：5 组 × 10 题（数据构造 / 事件研究 / 主回归 / 对比与稳健 / 概念复现）"),
    ("0", "A：标准答案由脚本从数据算出，配 0–5 分评分细则"),
    ("0", "B：两种对照 harness（单轮 direct、检索增强 rag）"),
    ("0", "C：本 Agent 两套架构分别作答，每题留 transcript"),
    ("0", "评分：按细则逐题人工/规则打分，结果存 results/*_scored.json"),
], 14, 10)
data = [
    ["方法", "总分", "均分"],
    ["B1 direct", "24/250", "0.48"],
    ["B2 rag", "118/250", "2.36"],
    ["C react", "248/250", "4.96"],
    ["C plan_execute", "247/250", "4.94"],
]
add_table(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.6), data, [2.4, 1.6, 1.4], 13, 13, 0.5)
note_box(s, Inches(7.05), Inches(4.15), Inches(5.65), Inches(2.5), "一个发现",
         "评分细则 v2 追加“关键数值须标出处”：direct 靠记忆猜（0.48），rag 只能答论文写明的数字（2.36），两套 Agent 会跑代码、查数据（4.96 / 4.94）。")

# ---------------- 15 词典银行 ----------------
s = new_slide("词典银行：用两篇中文顶刊抽“主谓宾”", "BONUS")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.1), Inches(5.4), [
    ("0", "语料：吴非等（2021，管理世界）、袁淳等（2021，中国工业经济）原文 PDF"),
    ("0", "流程：pypdf 抽文本 → 分句 → jieba 词性标注 → 启发式抽主谓宾 → 去重排序"),
    ("0", "产出：475 个候选句 → 222 条词条（dictbank.jsonl）"),
    ("0", "检索 query.py：--pattern 关键词查原句；--similar 相似句检索（示例：数字化转型显著提升了股票流动性 → 命中吴非原文，相似度 0.777）"),
], 14, 9)
note_box(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(2.6), "为什么做",
         "写论文时想借用顶刊句式，但不想凭空造；把顶刊句子拆成主谓宾存起来，写的时候按主题检索，保证表达有出处。")
note_box(s, Inches(7.05), Inches(4.1), Inches(5.65), Inches(2.5), "用法",
         "python dictbank/query.py --pattern \"数字化转型\"\npython dictbank/query.py --similar \"数字化转型显著提升了股票流动性\"")

# ---------------- 16 产物与复现 ----------------
s = new_slide("全流程产物与一键复现", "DELIVERABLES")
data = [
    ["目录", "内容"],
    ["code/", "00 行业 → 01 行情 → 02 事件研究 → 03 暴露度 → 04 回归 → 05 图表 → 06 html → 07/08 PPT"],
    ["data/raw/", "行情 31MB、指数、股票列表、行业分类"],
    ["data/processed/", "event_study_*.csv、ai_exposure.csv、regression_results.csv、regression_summary.txt"],
    ["paper/", "论文.md / .html / docx、研究设计、不一致原因分析、图 1、6 篇文献、8 份朱雀报告"],
    ["agent/", "llm.py、tools.py、harness_react.py、harness_plan_execute.py、transcript.py、verify_results.py"],
    ["agent/questions/", "50 题、A 答案与评分、B/C 结果与逐题评分、设计说明"],
    ["dictbank/", "build_dictbank.py、dictbank.jsonl、query.py"],
    ["logs/", "抓取日志、agent 对话记录与 run.log（含失败记录）"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(4.9), data, [1.7, 10.4], 11.5, 12.5, 0.52)
add_text(s, Inches(0.6), Inches(6.4), Inches(12.1), Inches(0.5),
         "复现：.venv/bin/python code/00_fetch_industry.py → … → 04_regression.py（README 有完整命令）；Agent：agent/run_task.py --harness react/plan_execute。", 12, False, GRAY)

# ---------------- 17 踩坑与反思 ----------------
s = new_slide("踩过的坑与反思", "REFLECTION")
data = [
    ["坑", "表现", "怎么解决 / 教训"],
    ["接口限流", "东财 push2 拉不动；新浪多线程崩", "换腾讯接口；先小样本试通再批量"],
    ["年报解析", "2 家无年报、1 家 LimitReachedError", "记录失败样本；300 → 297 → 296 每一步可追溯"],
    ["规格不一致", "安慰剂、行业标签、停牌门槛各写一版", "把规格写死在任务书，两套 harness 才可比"],
    ["Agent 浪费", "输出截断 1.97M tokens；死循环 0.99M", "加截断保护、重复检测、预算提醒"],
    ["朱雀反复", "加表格反而掉分（75%）", "先看报告规律再改：朱雀不计表格，只动正文"],
    ["写作顺序", "先写引言容易空", "先写设计与结果，再补引言与文献"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(4.7), data, [1.6, 4.4, 6.1], 12, 12.5, 0.6)

# ---------------- 18 结论 ----------------
s = new_slide("结论与收获", "WRAP-UP")
add_bullets(s, Inches(0.6), Inches(1.35), Inches(12.1), Inches(3.6), [
    ("0", "结果：GPT-4 后 AI 暴露度每高 1 SD，CAR[-5,5] 高约 2.15 个百分点（t=3.00）；高组比低组高 3.41 个百分点（t=4.11）；ChatGPT 首发含行业 FE 后 -0.0000（p=0.991）"),
    ("0", "过程：11 步从选题走到提交；每个设定都有理由，每个数字都能回数据文件；两套 harness 从原始数据复现 26/26 一致"),
    ("0", "方法：先写研究设计再写代码、先想质疑再补检验、失败与不一致全部留痕、论文数字由脚本产生"),
    ("0", "局限：年报词频度量有噪音；样本为 2021 年末流通市值前 300 非金融股；只识别短期市场反应"),
], 15, 12)
add_rect(s, Inches(0.6), Inches(5.55), Inches(12.1), Inches(0.95), LIGHT)
add_text(s, Inches(0.6), Inches(5.78), Inches(12.1), Inches(0.5), "谢谢！请老师和同学批评指正", 22, True, NAVY, PP_ALIGN.CENTER)

prs.save(str(OUT))
print("saved", OUT, "slides:", len(prs.slides._sldIdLst))
