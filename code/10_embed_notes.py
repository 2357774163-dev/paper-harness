"""10 把讲稿写入两份汇报 PPT 的备注栏（按"## 第 N 页"小节对应）。

运行：.venv/bin/python code/10_embed_notes.py
注意：需在 07/08 生成 PPT 之后、09 插入看板之前运行（09 会再按页序重排备注）。
"""
import re
from pathlib import Path
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[1]


def embed(pptx_path, md_path):
    md = open(md_path, encoding="utf-8").read()
    parts = re.split(r"## 第 (\d+) 页[^\n]*\n", md)
    notes = {}
    for i in range(1, len(parts), 2):
        notes[int(parts[i])] = re.sub(r"\n---+\s*$", "", parts[i + 1].strip()).strip()
    prs = Presentation(str(pptx_path))
    for idx, s in enumerate(prs.slides, 1):
        s.notes_slide.notes_text_frame.text = notes.get(idx, "")
    prs.save(str(pptx_path))
    print("notes embedded ->", pptx_path.name, len(notes))


embed(ROOT / "汇报_生成式AI与企业价值.pptx", ROOT / "讲稿_汇报.md")
embed(ROOT / "汇报_过程版_生成式AI与企业价值.pptx", ROOT / "讲稿_过程版.md")
