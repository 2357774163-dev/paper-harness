"""09 在两份汇报 PPT 的最前面（封面之后）插入"50 题评测看板"页，并重排备注。

运行：.venv/bin/python code/09_insert_dashboard.py
"""
import re
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parents[1]
NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x86, 0xAB)
DARK = RGBColor(0x22, 0x22, 0x22)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT = RGBColor(0xF2, 0xF5, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x2E, 0x9E, 0x6B)
ORANGE = RGBColor(0xE0, 0x8A, 0x2E)
FONT = "PingFang SC"

DASH_NOTE = """这一页是 50 道题的评测看板，先看结论：同一个大模型，按评分细则 v2（关键数值必须标出处，未标扣 1 分），单轮问答 9.6%、检索增强 47.2%、我自建的两套 Agent 是 99.2% 和 98.8%。

口径：正确率 = 均分 ÷ 5；v2 细则追加一条——关键数值/结论须标可核对出处，未标在该题原分扣 1 分（ReAct 被扣 2 题、Plan-Execute 被扣 3 题，均为答案正确但未标出处）；总耗时取该组 50 题日志首末时间戳之差（ReAct 8.4 分钟、Plan-Execute 15.5 分钟）；Token 为 API 会话累计；成本按官方价估算。

分题组看：direct 在“数据构造”只有 0.3 分，靠记忆猜；rag 能答论文里写明的数字（对比与稳健 2.9），但“概念与复现”只有 1.6；两套 Agent 各题组 4.9–5.0。

一句话：四个系统用的是同一个大模型，差距来自 harness，不是模型。"""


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


def add_rect(slide, x, y, w, h, color):
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    sp.fill.solid()
    sp.fill.fore_color.rgb = color
    sp.line.fill.background()
    sp.shadow.inherit = False
    return sp


def add_text(slide, x, y, w, h, text, size=16, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    _set_font(r, size, bold, color)
    return tb


def add_table(slide, x, y, w, h, data, col_w=None, font_size=12, header_size=12.5, row_h=0.4, highlight=None):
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
                color = DARK
                if highlight and r in highlight:
                    color = highlight[r]
                _set_font(run, font_size, r in highlight if highlight else False, color)
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE if r % 2 == 1 else LIGHT
    return tbl


def build_dashboard_slide(prs, page_no):
    BLANK = prs.slide_layouts[6]
    s = prs.slides.add_slide(BLANK)
    W = prs.slide_width
    add_rect(s, 0, 0, W, Inches(0.92), NAVY)
    add_rect(s, 0, Inches(0.92), W, Inches(0.06), BLUE)
    add_text(s, Inches(0.55), Inches(0.18), Inches(9.6), Inches(0.6), "50 题评测看板：正确率与运行效率", 24, True, WHITE)
    add_text(s, Inches(9.9), Inches(0.28), Inches(2.9), Inches(0.4), "50 QUESTIONS", 12, False, RGBColor(0xC9, 0xD6, 0xE8), PP_ALIGN.RIGHT)
    add_text(s, Inches(0.55), Inches(7.08), Inches(7), Inches(0.3), "生成式 AI 冲击与企业价值 ｜ 课程作业汇报", 10, False, GRAY)
    add_text(s, Inches(12.2), Inches(7.08), Inches(0.7), Inches(0.3), str(page_no), 10, False, GRAY, PP_ALIGN.RIGHT)

    # 总表
    data = [
        ["系统", "正确率 / 均分", "总耗时", "单题耗时中位数", "总 Token", "估算成本"],
        ["B1 direct（单轮问答）", "9.6% / 0.48", "—", "—", "8,924", "¥0.06"],
        ["B2 rag（检索增强）", "47.2% / 2.36", "—", "—", "28,232", "¥0.07"],
        ["C ReAct（自建 Agent）", "99.2% / 4.96", "8.4 分钟", "9.0 秒", "3,054,003", "¥6.43"],
        ["C Plan-Execute（自建 Agent）", "98.8% / 4.94", "15.5 分钟", "14.0 秒", "1,745,465", "¥4.00"],
    ]
    hl = {1: ORANGE, 2: ORANGE, 3: GREEN, 4: GREEN}
    add_table(s, Inches(0.6), Inches(1.28), Inches(12.1), Inches(2.0), data, [2.9, 1.9, 1.4, 1.9, 1.8, 1.3], 12.5, 12.5, 0.42, hl)

    # 分题组表
    data2 = [
        ["方法", "A 样本与数据构造", "B 事件研究", "C 主回归与解释", "D 对比与稳健性", "E 概念与复现"],
        ["B1 direct", "0.3", "1.0", "0.5", "0.4", "0.2"],
        ["B2 rag", "2.4", "2.3", "2.6", "2.9", "1.6"],
        ["C ReAct", "5.0", "5.0", "4.9", "5.0", "4.9"],
        ["C Plan-Execute", "5.0", "5.0", "4.9", "4.9", "4.9"],
    ]
    add_table(s, Inches(0.6), Inches(3.62), Inches(12.1), Inches(2.0), data2, [2.0, 1.9, 1.4, 1.7, 1.7, 1.4], 12, 12, 0.42, hl)

    # 结论条
    add_rect(s, Inches(0.6), Inches(5.92), Inches(12.1), Inches(0.78), LIGHT)
    add_rect(s, Inches(0.6), Inches(5.92), Inches(0.07), Inches(0.78), ORANGE)
    add_text(s, Inches(0.85), Inches(6.08), Inches(11.7), Inches(0.5),
             "结论（评分细则 v2：关键数值须标出处，未标扣 1 分）：同一大模型下，单轮问答只会背，检索能答写明的数字，自建 Agent 会读数据、跑代码、自检核对。", 14, True, NAVY)
    add_text(s, Inches(0.6), Inches(6.78), Inches(12.1), Inches(0.3),
             "口径：正确率 = 均分 ÷ 5；v2 细则要求关键数值标出处（未标扣 1 分）；耗时取日志首末时间戳；Token 为 API 会话累计；成本按官方价估算。", 10, False, GRAY)
    s.notes_slide.notes_text_frame.text = DASH_NOTE
    return s


def move_slide_to_front_after_cover(prs, slide):
    sldIdLst = prs.slides._sldIdLst
    el = sldIdLst[-1]
    sldIdLst.remove(el)
    sldIdLst.insert(1, el)


def insert_dashboard(path, note_file):
    prs = Presentation(path)
    if len(prs.slides) > 1 and any(
        sh.has_text_frame and sh.text_frame.text.startswith("50 题评测看板") for sh in prs.slides[1].shapes
    ):
        print("already inserted:", path.name)
        return
    n = len(prs.slides)
    s = build_dashboard_slide(prs, page_no=2)
    move_slide_to_front_after_cover(prs, s)
    # 重排页码与备注
    md = open(note_file, encoding="utf-8").read()
    parts = re.split(r"## 第 (\d+) 页[^\n]*\n", md)
    old_notes = {}
    for i in range(1, len(parts), 2):
        old_notes[int(parts[i])] = re.sub(r"\n---+\s*$", "", parts[i + 1].strip()).strip()
    for idx, sl in enumerate(prs.slides, 1):
        if idx == 2:
            continue
        # 页码
        for shp in sl.shapes:
            if shp.has_text_frame and shp.text_frame.text.strip() == str(idx - 1) and shp.width < Inches(1):
                shp.text_frame.paragraphs[0].runs[0].text = str(idx)
        old = idx - 1 if idx > 2 else idx
        if old in old_notes:
            sl.notes_slide.notes_text_frame.text = old_notes[old]
    prs.save(str(path))
    print("inserted dashboard ->", path.name, "slides:", len(prs.slides._sldIdLst), "(was", n, ")")


insert_dashboard(ROOT / "汇报_生成式AI与企业价值.pptx", ROOT / "讲稿_汇报.md")
insert_dashboard(ROOT / "汇报_过程版_生成式AI与企业价值.pptx", ROOT / "讲稿_过程版.md")
