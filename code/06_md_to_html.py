"""06 将 paper/论文.md 转为排版美观的 paper/论文.html（可直接浏览器打开/打印为 PDF）。"""
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"

CSS = """
:root{--ink:#1a1a1a;--muted:#555;--line:#cfc8b8;--accent:#8a2f2f;}
*{box-sizing:border-box}
body{margin:0;background:#f3f0e8;color:var(--ink);
  font-family:"Songti SC","Noto Serif SC","SimSun",Georgia,serif;line-height:1.85;font-size:15.5px;}
.page{max-width:860px;margin:28px auto;background:#fffdf8;padding:56px 64px 72px;
  box-shadow:0 2px 18px rgba(0,0,0,.08);border-top:4px solid var(--accent);}
h1{font-size:26px;text-align:center;line-height:1.4;margin:0 0 22px;letter-spacing:.02em;}
h2{font-size:19px;margin:32px 0 12px;border-left:4px solid var(--accent);padding-left:10px;}
h3{font-size:16.5px;margin:22px 0 8px;}
p{margin:0 0 12px;text-align:justify;text-indent:2em;}
p:has(> strong:first-child){text-indent:0;}
strong{font-weight:700;}
em{font-style:italic;}
blockquote{margin:0 0 18px;padding:14px 18px;background:#f7f3e8;border-left:3px solid var(--line);}
blockquote p{text-indent:0;margin:0 0 6px;}
table{border-collapse:collapse;width:100%;margin:10px 0 20px;font-size:14px;}
th,td{border-bottom:1px solid var(--line);padding:7px 10px;}
thead th{background:#f7f3e8;font-weight:700;text-align:left;border-top:1.5px solid var(--ink);}
tbody tr:last-child td{border-bottom:1.5px solid var(--ink);}
td:not(:first-child),th:not(:first-child){text-align:center;}
img{display:block;max-width:100%;margin:14px auto 6px;}
img + p{text-align:center;text-indent:0;color:var(--muted);font-size:13.5px;}
.formula{text-align:center;margin:12px 0;font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:15.5px;}
.math{font-family:Georgia,"Times New Roman",serif;font-style:italic;}
hr{border:none;border-top:1px solid var(--line);margin:28px 0;}
ol,ul{padding-left:1.6em;}
li{margin-bottom:5px;}
@media print{body{background:#fff}.page{box-shadow:none;margin:0;max-width:none;padding:0}}
@media (max-width:700px){.page{padding:28px 18px}}
"""

FORMULAS = {
    r"AIExposure_i = \frac{\text{AI 关键词出现次数}_i}{\text{年报总字符数}_i} \times 10000":
        "AIExposure<sub>i</sub> = （AI 关键词出现次数<sub>i</sub> ÷ 年报总字符数<sub>i</sub>）× 10000",
    r"R_{it} = \alpha_i + \beta_i R_{mt} + \varepsilon_{it}":
        "R<sub>it</sub> = α<sub>i</sub> + β<sub>i</sub>R<sub>mt</sub> + ε<sub>it</sub>",
    r"CAR_i = \alpha + \beta \cdot AIExposure_i + \gamma \cdot Controls_i + \delta_j + \varepsilon_i":
        "CAR<sub>i</sub> = α + β·AIExposure<sub>i</sub> + γ·Controls<sub>i</sub> + δ<sub>j</sub> + ε<sub>i</sub>",
}


def clean_inline(m: re.Match) -> str:
    s = m.group(1)
    repl = {
        r"\hat\alpha_i": "α̂<sub>i</sub>", r"\hat\beta_i": "β̂<sub>i</sub>",
        r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\delta": "δ", r"\varepsilon": "ε",
        r"\cdot": "·", r"\times": "×", r"\sum": "Σ", r"\ln": "ln", r"\frac": "",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    s = s.replace("{", "").replace("}", "")
    return f'<span class="math">{s}</span>'


def convert(md_text: str) -> str:
    # 块级公式
    def block(m):
        inner = m.group(1).strip()
        html = FORMULAS.get(inner)
        if html is None:
            html = clean_inline(re.match(r"(.*)", inner)).replace('<span class="math">', "").replace("</span>", "")
        return f'\n<div class="formula">{html}</div>\n'
    md_text = re.sub(r"\$\$(.+?)\$\$", block, md_text, flags=re.S)
    # 行内公式
    md_text = re.sub(r"(?<!\$)\$([^$\n]+?)\$(?!\$)", clean_inline, md_text)
    html = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
    return html


def main():
    md_text = (PAPER / "论文.md").read_text(encoding="utf-8")
    body = convert(md_text)
    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>生成式 AI 冲击与企业价值——基于 GPT-4 发布的准自然实验</title>
<style>{CSS}</style>
</head>
<body>
<div class="page">
{body}
</div>
</body>
</html>
"""
    out = PAPER / "论文.html"
    out.write_text(page, encoding="utf-8")
    print("saved", out)


if __name__ == "__main__":
    main()
