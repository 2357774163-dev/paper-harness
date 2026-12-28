"""07 生成课程汇报 PPT（汇报_生成式AI与企业价值.pptx）。

运行：.venv/bin/python code/07_make_slides.py
依赖：python-pptx；图片取自 paper/figures/。
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "汇报_生成式AI与企业价值.pptx"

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
    for tag in ("a:ea", "a:cs"):
        el = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag.split(":")[1])
        if el is None:
            el = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}" + tag.split(":")[1], {})
            rPr.append(el)
        el.set("typeface", name)


def add_rect(slide, x, y, w, h, color, line=None):
    from pptx.enum.shapes import MSO_SHAPE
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


def add_bullets(slide, x, y, w, h, items, size=17, gap=8, color=DARK, bullet_color=BLUE):
    """items: list of (level, text) or str; level 0/1."""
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
        p.line_spacing = 1.15
        if lvl == 0:
            rb = p.add_run()
            rb.text = "▪ "
            _set_font(rb, size, True, bullet_color)
            r = p.add_run()
            r.text = txt
            _set_font(r, size, False, color)
        else:
            p.level = 1
            rb = p.add_run()
            rb.text = "· "
            _set_font(rb, size - 2, True, GRAY)
            r = p.add_run()
            r.text = txt
            _set_font(r, size - 2, False, GRAY)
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
    add_text(s, Inches(0.55), Inches(0.18), Inches(9.6), Inches(0.6), title, 24, True, WHITE)
    if kicker:
        add_text(s, Inches(9.9), Inches(0.28), Inches(2.9), Inches(0.4), kicker, 12, False, RGBColor(0xC9, 0xD6, 0xE8), PP_ALIGN.RIGHT)
    # footer
    add_text(s, Inches(0.55), Inches(7.08), Inches(7), Inches(0.3),
             "生成式 AI 冲击与企业价值 ｜ 课程作业汇报", 10, False, GRAY)
    add_text(s, Inches(12.2), Inches(7.08), Inches(0.7), Inches(0.3), str(len(prs.slides.__iter__.__self__._sldIdLst)), 10, False, GRAY, PP_ALIGN.RIGHT)
    return s


def note_box(slide, x, y, w, h, title, text, fill=LIGHT, tcolor=NAVY):
    add_rect(slide, x, y, w, h, fill)
    add_rect(slide, x, y, Inches(0.07), h, BLUE)
    add_text(slide, x + Inches(0.22), y + Inches(0.12), w - Inches(0.36), Inches(0.35), title, 14, True, tcolor)
    add_text(slide, x + Inches(0.22), y + Inches(0.52), w - Inches(0.36), h - Inches(0.6), text, 13, False, DARK)


# ---------------- 1 封面 ----------------
s = prs.slides.add_slide(BLANK)
add_rect(s, 0, 0, W, prs.slide_height, NAVY)
add_rect(s, 0, Inches(5.05), W, Inches(0.05), ACCENT)
add_text(s, Inches(0.9), Inches(1.55), Inches(11.5), Inches(0.5), "课程作业汇报 ｜ 金融计量学", 16, False, RGBColor(0xC9, 0xD6, 0xE8))
add_text(s, Inches(0.9), Inches(2.15), Inches(11.8), Inches(1.0), "生成式 AI 冲击与企业价值", 44, True, WHITE)
add_text(s, Inches(0.9), Inches(3.15), Inches(11.8), Inches(0.7), "——基于 GPT-4 发布的准自然实验", 26, False, RGBColor(0xDC, 0xE6, 0xF2))
add_text(s, Inches(0.9), Inches(5.45), Inches(11.8), Inches(0.5), "论文 + Harness Agent（自建 ReAct / Plan-Execute 双架构）", 18, False, WHITE)
add_text(s, Inches(0.9), Inches(6.05), Inches(11.8), Inches(0.4), "汇报人：____________　　日期：2026 年 12 月", 14, False, RGBColor(0xC9, 0xD6, 0xE8))

# ---------------- 2 大纲 ----------------
s = new_slide("汇报大纲", "OUTLINE")
items = [
    ("1", "研究问题与识别策略", "GPT-4 发布外生冲击、赋能 vs 替代、三个假说"),
    ("2", "数据与 AI 暴露度指标", "3677 只 A 股、300 份年报 PDF、核心 / 宽两套口径"),
    ("3", "实证结果与稳健性", "主回归 0.0215、分组 3.41pp、ChatGPT 对比、4 个安慰剂"),
    ("4", "Harness Agent 与双架构复现", "自建 API 层 + 工具层 + ReAct / Plan-Execute，26/26 一致"),
    ("5", "50 题评测、词典银行与合规", "A/B/C 评分、222 条主谓宾词库、朱雀 AI 率 8.75%"),
]
y = 1.35
for num, t1, t2 in items:
    add_rect(s, Inches(0.7), Inches(y), Inches(0.62), Inches(0.62), NAVY)
    add_text(s, Inches(0.7), Inches(y + 0.1), Inches(0.62), Inches(0.45), num, 22, True, WHITE, PP_ALIGN.CENTER)
    add_text(s, Inches(1.55), Inches(y + 0.02), Inches(9.8), Inches(0.4), t1, 20, True, DARK)
    add_text(s, Inches(1.55), Inches(y + 0.42), Inches(10.6), Inches(0.35), t2, 13, False, GRAY)
    y += 1.08

# ---------------- 3 研究问题与 IDEA ----------------
s = new_slide("研究问题与 IDEA", "1 / 研究问题")
add_bullets(s, Inches(0.6), Inches(1.35), Inches(6.1), Inches(5.4), [
    ("0", "事件：2023-03-15 GPT-4 发布；对比 2022-11-30 ChatGPT 首发"),
    ("0", "问题：面对生成式 AI 冲击，高暴露企业被市场定价为“赋能”还是“替代”？"),
    ("0", "识别：技术冲击外生；冲击前（2021 年报）的企业 AI 暴露度在截面上差异巨大"),
    ("0", "数据独特：逐份解析 2021 年年报 PDF 自建企业层面 AI 暴露度，而非行业代理"),
    ("0", "对比设计：两次冲击相隔 105 天，可检验市场定价层级的变化"),
], 16, 10)
note_box(s, Inches(7.05), Inches(1.35), Inches(5.65), Inches(2.3), "三个假说",
         "H1 赋能：GPT-4 后 AI 暴露度越高，CAR 越高\nH2 行业层面：ChatGPT 首发时定价在行业层面，控制行业 FE 后不显著\nH3 异质性：效应在科技/非科技、大/小公司中均存在")
note_box(s, Inches(7.05), Inches(3.85), Inches(5.65), Inches(2.55), "边际贡献",
         "① 数据：年报文本自建 AI 暴露度（核心 14 词 / 宽口径 22 词）\n② 发现：定价从行业层面扩散到企业层面（ChatGPT → GPT-4）\n③ 可复现：全部公开数据，两套 harness 从原始数据独立复现")

# ---------------- 4 数据与样本 ----------------
s = new_slide("数据与样本", "2 / 数据")
data = [
    ["数据 / 样本", "来源与口径"],
    ["个股日行情、沪深300", "公开行情接口（后复权收盘、成交额、换手率），2021-09-01 至 2023-04-28"],
    ["行业分类", "公开行业分类数据；观测数 ≥ 5 的 21 个行业单独设 FE，其余归“其他”（40 家）"],
    ["年报文本", "巨潮资讯网 2021 年年度报告 PDF，pypdf 提取，297 份合计 7606 万字"],
    ["事件研究样本", "2021-09-01 前上市、剔除 ST 与金融：3677 只 → 3669 只有效 CAR"],
    ["文本与回归样本", "2021 年末流通市值前 300 → 2 家无年报、1 家解析失败 → 297 → 回归 296 家"],
    ["事件与窗口", "主事件 2023-03-15；对照 2022-11-30；估计窗 [-250,-30]（221 交易日，最少 120）"],
]
add_table(s, Inches(0.6), Inches(1.35), Inches(12.1), Inches(4.3), data, [2.2, 7.6], 12.5, 13.5, 0.52)
add_text(s, Inches(0.6), Inches(6.0), Inches(12.1), Inches(0.6),
         "事件窗口：[-1,1]、[-5,5]、[-10,10]；行情接口与年报全部公开，不涉及商业数据库。", 13, False, GRAY)

# ---------------- 5 AI 暴露度 ----------------
s = new_slide("AI 暴露度指标构造", "2 / 指标")
add_rect(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(0.85), LIGHT)
add_text(s, Inches(0.9), Inches(1.45), Inches(11.6), Inches(0.55),
         "AIExposure_i = 年报中 AI 关键词出现次数_i ÷ 年报总字符数_i × 10000（每万字词频）", 19, True, NAVY)
add_bullets(s, Inches(0.6), Inches(2.45), Inches(6.0), Inches(4.3), [
    ("0", "核心口径 14 词：人工智能、大模型、大语言模型、机器学习、深度学习、神经网络、自然语言处理、计算机视觉、语音识别、知识图谱、生成式、AIGC、ChatGPT、预训练模型"),
    ("0", "宽口径 22 词：核心 + 8 个应用词（智能驾驶、自动驾驶、智能客服、智能机器人、智能制造、智能算法、AI、算法）"),
    ("0", "回归前取 ln(1+x) 并 z-score 标准化"),
], 14, 10)
note_box(s, Inches(6.95), Inches(2.45), Inches(5.75), Inches(2.0), "297 份 2021 年报的词频事实",
         "“人工智能”776 次 / 134 家（45.1%）\n“机器学习”20 次 / 12 家；“深度学习”33 次 / 17 家\n“大模型”3 次 / 1 家；“ChatGPT”“AIGC”“生成式”各 0 家")
note_box(s, Inches(6.95), Inches(4.6), Inches(5.75), Inches(2.0), "分布特征",
         "宽口径：均值 0.4393、中位数 0.0979、最大 11.19，> 0 共 208 家\n核心口径：均值 0.1225、中位数 0，> 0 共 135 家\n两套口径相关系数 0.813；前三 sz002230 11.19、sz002236 11.10、sz002415 7.80")

# ---------------- 6 研究设计 ----------------
s = new_slide("研究设计：市场模型 + 横截面回归", "3 / 设计")
add_bullets(s, Inches(0.6), Inches(1.35), Inches(6.0), Inches(5.3), [
    ("0", "正常收益（市场模型）：R_it = α_i + β_i · R_mt + ε_it，估计窗 [-250,-30]，至少 120 个有效交易日"),
    ("0", "异常收益：AR_it = R_it − (α_i + β_i · R_mt)；CAR_i = Σ AR_it"),
    ("0", "横截面回归：CAR_i = α + β · AIExposure_i + γ · Controls_i + δ_j + ε_i"),
    ("0", "Controls：规模 ln(成交额/换手率)、换手率、波动率、动量、Beta"),
    ("0", "行业固定效应 δ_j；HC1 异方差稳健标准误"),
], 16, 12)
data = [
    ["变量", "定义"],
    ["CAR[-1,1] / [-5,5] / [-10,10]", "事件窗口累计异常收益"],
    ["AI 暴露度（宽/核心）", "词频 / 总字符 × 10000，ln(1+x) 后 z 标准化"],
    ["规模", "ln(事件前一日成交额 / 换手率)"],
    ["换手率 / 波动率 / 动量", "估计窗均值 / 日收益标准差 / 累计收益"],
    ["Beta", "市场模型估计的 β"],
]
add_table(s, Inches(6.85), Inches(1.35), Inches(5.85), Inches(2.9), data, [2.4, 3.45], 11.5, 12.5, 0.42)

# ---------------- 7 主结果 ----------------
s = new_slide("主结果：GPT-4 发布后高暴露公司 CAR 显著更高", "3 / 结果")
data = [
    ["规格（被解释变量 CAR）", "系数", "稳健 SE", "t", "p", "N", "R²"],
    ["(1) [-5,5] 含行业 FE", "0.0215", "0.0072", "3.00", "0.003", "296", "0.359"],
    ["(2) [-5,5] 无行业 FE", "0.0272", "0.0057", "4.78", "<0.001", "296", "0.271"],
    ["(3) [-1,1] 含行业 FE", "0.0025", "0.0020", "1.28", "0.201", "296", "0.245"],
    ["(4) [-10,10] 含行业 FE", "0.0342", "0.0086", "3.97", "<0.001", "296", "0.399"],
    ["(5) [-5,5] 核心口径", "0.0232", "0.0097", "2.38", "0.018", "296", "0.373"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(2.9), data, [3.0, 1.0, 1.1, 0.8, 0.9, 0.8, 0.9], 12.5, 13, 0.46)
add_bullets(s, Inches(0.6), Inches(4.35), Inches(6.6), Inches(2.4), [
    ("0", "含控制变量与行业 FE：系数 0.0215（t=3.00，p=0.003）"),
    ("0", "经济含义：暴露度每高 1 个标准差，CAR[-5,5] 高约 2.15 个百分点（0.29 个标准差）"),
    ("0", "不加行业 FE 仍显著（0.0272）→ 不是行业间差异驱动"),
    ("0", "[-10,10] 放大到 0.0342，核心口径 0.0232 方向一致"),
], 14, 8)
s.shapes.add_picture(str(ROOT / "paper" / "figures" / "fig_ar_path_gpt4.png"), Inches(7.55), Inches(4.3), width=Inches(5.0))

# ---------------- 8 分组与异质性 ----------------
s = new_slide("分组比较与异质性", "3 / 结果")
add_rect(s, Inches(0.6), Inches(1.3), Inches(5.9), Inches(2.05), LIGHT)
add_rect(s, Inches(0.6), Inches(1.3), Inches(0.07), Inches(2.05), ACCENT)
add_text(s, Inches(0.85), Inches(1.42), Inches(5.5), Inches(0.4), "按宽口径中位数分组（各 148 家）", 15, True, NAVY)
add_text(s, Inches(0.85), Inches(1.88), Inches(5.5), Inches(1.3),
         "高暴露组 CAR[-5,5] 均值 1.55%，低暴露组 -1.87%\n差异 3.41 个百分点，Welch t = 4.11，p = 0.0001\n[-10,10] 两组差 4.14 个百分点", 14, False, DARK)
data = [
    ["异质性分组", "系数", "p", "N", "R²"],
    ["科技行业", "0.0167", "0.021", "50", "0.396"],
    ["非科技行业", "0.0235", "0.022", "246", "0.249"],
    ["大公司（规模 > 中位数）", "0.0259", "0.004", "148", "0.302"],
    ["小公司", "0.0282", "<0.001", "148", "0.258"],
]
add_table(s, Inches(6.85), Inches(1.3), Inches(5.85), Inches(2.05), data, [2.5, 1.0, 0.9, 0.8, 0.9], 12, 12.5, 0.4)
add_bullets(s, Inches(0.6), Inches(3.6), Inches(6.0), Inches(3.3), [
    ("0", "图 1：事件前两组 AR 走势接近；事件后第 2–8 日高暴露组持续跑赢，单日差最大 1.10 个百分点"),
    ("0", "异质性：科技/非科技、大/小公司系数均为正且显著（0.0167–0.0282），不是只存在于科技板块或大公司 → H3 成立"),
    ("0", "分组均值：Beta 0.9701 vs 0.9022，波动率 0.0253 vs 0.0231，规模 24.8848 vs 24.9683，差异不大"),
], 14, 10)
s.shapes.add_picture(str(ROOT / "paper" / "figures" / "fig_ar_path_gpt4.png"), Inches(6.95), Inches(3.55), width=Inches(5.3))

# ---------------- 9 对比事件 ----------------
s = new_slide("对比事件：ChatGPT 首发（2022-11-30）", "3 / 结果")
data = [
    ["规格", "系数", "稳健 SE", "t", "p", "N", "R²"],
    ["(1) [-5,5] 含行业 FE", "-0.0000", "0.0037", "-0.01", "0.991", "295", "0.391"],
    ["(2) [-5,5] 无行业 FE", "-0.0094", "0.0031", "-3.01", "0.003", "295", "0.251"],
    ["(3) [-10,10] 含行业 FE", "-0.0011", "0.0045", "-0.24", "0.808", "295", "0.516"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(1.9), data, [3.0, 1.0, 1.1, 0.8, 0.9, 0.8, 0.9], 13, 13, 0.46)
add_bullets(s, Inches(0.6), Inches(3.45), Inches(12.1), Inches(3.2), [
    ("0", "含行业 FE 后系数 -0.0000（p=0.991）：企业层面 AI 暴露度对 CAR 无任何解释力"),
    ("0", "不加行业 FE 时系数 -0.0094（p=0.003）显著为负：差异来自行业层面（2022 年末科技板块轮动压力）"),
    ("0", "含义：ChatGPT 首发时市场只在行业层面反应；到 GPT-4 发布，同一行业内才区分出 AI 受益者 → 定价从行业扩散到企业，H2 成立"),
    ("0", "两次冲击相隔 105 天，暴露度指标不变（同一份 2021 年报），差异只能来自市场认知的深化"),
], 15, 10)

# ---------------- 10 稳健性 ----------------
s = new_slide("稳健性检验", "3 / 稳健性")
data = [
    ["检验", "设计", "结果", "结论"],
    ["事件窗口", "[-1,1] / [-5,5] / [-10,10]", "0.0025（p=0.201）/ 0.0215 / 0.0342", "短窗不显著，反应逐步扩散"],
    ["更换口径", "核心 14 词 vs 宽 22 词", "核心 0.0232（p=0.018）", "方向与显著性一致"],
    ["安慰剂 4 日", "2022-06-15/08-17/09-15/10-19", "p=0.169 / 0.102 / 0.943 / 0.950", "均不显著，系数绝对值更小"],
    ["样本核对", "3677 行 → 3673 有效 CAR；300→297→296", "估计窗实际 208–221 日", "数据链条可追溯"],
]
add_table(s, Inches(0.6), Inches(1.35), Inches(12.1), Inches(3.2), data, [1.5, 3.2, 4.4, 2.4], 12, 13, 0.58)
note_box(s, Inches(0.6), Inches(5.0), Inches(5.9), Inches(1.55), "安慰剂设计的用意",
         "4 个日期都在 ChatGPT 发布之前、与 GPT-4 无关；若 AI 暴露度与收益有固有相关，应同样显著。")
note_box(s, Inches(6.85), Inches(5.0), Inches(5.85), Inches(1.55), "结论稳健",
         "换窗口、换口径、换事件日，主结果方向一致；4 个安慰剂日均不显著 → 不是伪相关。")

# ---------------- 11 Harness Agent 架构 ----------------
s = new_slide("Harness Agent：自建迷你 Codex", "4 / Agent")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.2), Inches(5.4), [
    ("0", "LLM API 调用层（agent/llm.py）：OpenAI 兼容接口（DeepSeek），记录 token 与成本，key 只读 .env、日志脱敏"),
    ("0", "工具层（agent/tools.py）：list_files / read_file / write_file / grep_text / run_python，全部限制在工作区内"),
    ("0", "架构一 ReAct（agent/harness_react.py）：Thought → Action → Observation 循环，模型自己决定下一步"),
    ("0", "架构二 Plan-Execute（agent/harness_plan_execute.py）：Planner 先出步骤 → Executor 逐步执行 → Replanner 修正"),
    ("0", "全程留痕（agent/transcript.py）：每次运行输出 transcript.jsonl、transcript.md、run.log、usage.json；失败记录同样保留"),
    ("0", "任务书：agent/tasks/reproduce_empirical.md，从 data/raw 独立复现论文全部结果"),
], 15, 10)
data = [
    ["文件", "作用"],
    ["agent/llm.py", "API 调用层（token / 成本记账）"],
    ["agent/tools.py", "工具层（文件 + Python 执行）"],
    ["agent/harness_react.py", "ReAct 架构"],
    ["agent/harness_plan_execute.py", "Plan-Execute 架构"],
    ["agent/verify_results.py", "26 项结果自动核对"],
    ["logs/agent/*", "对话记录 + log file"],
]
add_table(s, Inches(7.05), Inches(1.3), Inches(5.65), Inches(3.2), data, [2.6, 3.05], 11.5, 12.5, 0.44)

# ---------------- 12 双 harness 复现 ----------------
s = new_slide("双 Harness 独立复现：26/26 一致", "4 / 复现")
data = [
    ["harness", "LLM 调用", "tokens", "成本（元）", "核对结果"],
    ["ReAct", "17", "0.32M", "0.69", "26/26 一致"],
    ["Plan-Execute", "59", "0.70M", "1.57", "26/26 一致"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(1.75), data, [2.4, 1.6, 1.6, 1.8, 2.6], 13, 13.5, 0.5)
add_bullets(s, Inches(0.6), Inches(3.35), Inches(12.1), Inches(3.3), [
    ("0", "核对项（26 项）：主回归 5 个规格的系数 / SE / t / p / N / R²、分组 t 检验、4 组异质性、ChatGPT 对比 3 列、4 个安慰剂日、描述性统计"),
    ("0", "两套架构独立规划、独立写代码、独立执行，均从 data/raw 开始，结果与论文基准逐项吻合"),
    ("0", "数据链条：原始行情 31MB（2021-09-01 至 2023-04-28）→ 事件研究 → AI 暴露度 → 回归 → 核对报告 agent/outputs/verification_report.md"),
    ("0", "复现成本可控：单次 0.69–1.57 元；两套合计 2.26 元"),
], 15, 10)

# ---------------- 13 不一致与失败分析 ----------------
s = new_slide("不一致与失败：3 次不一致 + 2 次失败，全部修复", "4 / 分析")
data = [
    ["现象", "根因", "处理"],
    ["安慰剂系数与论文不符", "行业 FE 分组：4 事件合并 vs 逐事件分别分组", "任务书写死“合并后分组”，两套一致"],
    ["回归 N 与 R² 不符", "行业缺失值标签：“未知”单独成组 vs 并入“其他”", "统一为“未知”并纳入“其他”口径"],
    ["CAR 样本量差异", "停牌有效交易日门槛：≥2/3 窗口 vs 完整窗口", "统一为完整窗口"],
    ["write_file 反复失败（1.97M tokens）", "模型输出被截断，代码写不全", "harness 增加截断保护与重试"],
    ["重复探查死循环（0.99M tokens）", "模型反复读同一文件", "增加重复动作检测与预算提醒"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(3.6), data, [3.1, 4.3, 4.7], 11.5, 12.5, 0.56)
add_text(s, Inches(0.6), Inches(5.15), Inches(12.1), Inches(0.5),
         "失败运行日志保留在 logs/agent/*_FAILED_*；完整分析见 paper/不一致原因分析.md。修复后成本降到 0.37–0.69 元/次。", 13, False, GRAY)

# ---------------- 14 50 题评测 ----------------
s = new_slide("50 道题集：A 标准答案 / B 对照 / C 本 Agent", "5 / 评测")
data = [
    ["方法", "总分", "均分", "tokens", "成本（元）", "A 数据构造", "B 事件研究", "C 主回归", "D 稳健", "E 概念"],
    ["B1 direct（单轮）", "24/250", "0.48", "8,924", "0.06", "0.3", "1.0", "0.5", "0.4", "0.2"],
    ["B2 rag（检索增强）", "118/250", "2.36", "28,232", "0.07", "2.4", "2.3", "2.6", "2.9", "1.6"],
    ["C react（本 Agent）", "248/250", "4.96", "3.05M", "6.43", "5.0", "5.0", "4.9", "5.0", "4.9"],
    ["C plan_execute", "247/250", "4.94", "1.75M", "4.00", "5.0", "5.0", "4.9", "4.9", "4.9"],
]
add_table(s, Inches(0.6), Inches(1.3), Inches(12.1), Inches(2.35), data, [2.3, 1.1, 0.8, 1.0, 1.0, 1.2, 1.2, 1.0, 0.9, 0.9], 11.5, 12, 0.5)
add_bullets(s, Inches(0.6), Inches(3.95), Inches(12.1), Inches(2.7), [
    ("0", "题集 50 题 = 5 组 × 10 题（数据构造 / 事件研究 / 主回归 / 对比与稳健 / 概念复现），每题含 A 标准答案与 0–5 分评分细则"),
    ("0", "评分细则 v2 追加“关键数值须标出处”：B1 24/250（0.48）；B2 118/250（2.36），未标出处 35 题各扣 1 分"),
    ("0", "C 两套 Agent：ReAct 248/250（4.96）、Plan-Execute 247/250（4.94），仅 2–3 题因未标出处各扣 1 分"),
    ("0", "评测设计说明：agent/questions/设计说明.md；逐题结果：agent/questions/results/*.json"),
], 14, 9)

# ---------------- 15 词典银行与合规 ----------------
s = new_slide("词典银行 RAG、朱雀检测与提交清单", "5 / 合规")
add_bullets(s, Inches(0.6), Inches(1.3), Inches(6.0), Inches(5.4), [
    ("0", "词典银行（dictbank/）：语料为吴非等（2021，管理世界）+ 袁淳等（2021，中国工业经济）两篇原文 PDF"),
    ("0", "pypdf 抽文本 → 分句 → jieba 词性标注 → 启发式抽主谓宾：475 个候选句 → 222 条词条（dictbank.jsonl）"),
    ("0", "检索（query.py）：--pattern 按关键词查原句与主谓宾；--similar 按句子相似度找顶刊表达"),
    ("0", "朱雀检测：初检 AI 率约 84% → 经 15 版改写，最终 AI 率 8.75%、人工率 91.25%（报告 paper/朱雀检测报告_通过.pdf）"),
], 14, 9)
note_box(s, Inches(6.85), Inches(1.3), Inches(5.85), Inches(2.55), "提交清单",
         "GitHub（公开）：github.com/2357774163-dev/paper-harness\n论文、数据、代码、agent、题集、日志、4 篇英文文献、8 份朱雀报告\n内部网盘：提交包_内部网盘.zip（含中文文献原文、docx、全部报告）")
note_box(s, Inches(6.85), Inches(4.05), Inches(5.85), Inches(2.55), "红线与规范",
         "API key 只放 .env，不入库、日志脱敏，作业后已删除\n商业数据库 / 内部数据不上 GitHub（仅内部网盘）\n论文独立完成；全部数据公开、代码可复现")

# ---------------- 16 结论 ----------------
s = new_slide("结论与展望", "6 / 结论")
add_bullets(s, Inches(0.6), Inches(1.35), Inches(12.1), Inches(4.3), [
    ("0", "GPT-4 发布后，AI 暴露度每高 1 个标准差，CAR[-5,5] 高约 2.15 个百分点（t=3.00）；高暴露组比低暴露组高 3.41 个百分点（t=4.11）"),
    ("0", "该效应在 [-10,10] 窗口、核心口径、科技/非科技与大/小公司子样本中稳健；4 个安慰剂日均不显著"),
    ("0", "ChatGPT 首发时含行业 FE 后系数 -0.0000（p=0.991）→ 市场定价从行业层面扩散到企业层面"),
    ("0", "Harness Agent：自建 API 层 + 工具层 + 两套架构（ReAct / Plan-Execute），从 data/raw 独立复现 26/26 一致；50 题评测均分 4.96 / 4.94 vs 单轮 0.48"),
    ("0", "局限：暴露度基于年报词频（言行差异）；样本为 2021 年末流通市值前 300 非金融股；仅识别短期市场反应"),
], 16, 12)
add_rect(s, Inches(0.6), Inches(5.75), Inches(12.1), Inches(0.9), LIGHT)
add_text(s, Inches(0.6), Inches(5.95), Inches(12.1), Inches(0.5), "谢谢！请老师和同学批评指正", 22, True, NAVY, PP_ALIGN.CENTER)

prs.save(str(OUT))
print("saved", OUT, "slides:", len(prs.slides._sldIdLst))
