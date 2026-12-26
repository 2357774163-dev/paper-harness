"""核对 Harness Agent 的复现结果与论文基准结果是否一致。

用法：.venv/bin/python agent/verify_results.py [react plan_execute]
输出：agent/outputs/verification_report.md 与屏幕摘要
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402

PROC = ROOT / "data" / "processed"
OUT = ROOT / "agent" / "outputs"

# 容差：系数/均值 允许 1e-3 绝对误差；t 允许 0.05；p 允许 0.005（或相对 5%）
TOL_COEF, TOL_T, TOL_P, TOL_R2 = 1e-3, 0.05, 0.005, 5e-3


def ground_truth() -> dict:
    res = pd.read_csv(PROC / "regression_results.csv").set_index("spec")
    g4 = res.loc["M1_baseline_FE_m5p5"]
    cg = res.loc["C1_FE_m5p5"]
    gt = {
        "gpt4_main": {"n": int(g4["n"]), "coef": g4["coef"], "se": g4["se"], "t": g4["t"],
                      "p": g4["p"], "r2": g4["r2"]},
        "chatgpt_main": {"n": int(cg["n"]), "coef": cg["coef"], "se": cg["se"], "t": cg["t"], "p": cg["p"]},
        "placebo": {},
    }
    txt = (PROC / "regression_summary.txt").read_text(encoding="utf-8")
    m = re.search(r"高暴露组 N=(\d+), mean=([-\d.]+)\s*\n低暴露组 N=(\d+), mean=([-\d.]+)\s*\n"
                  r"差异=([-\d.]+), t=([-\d.]+), p=([-\d.]+)", txt)
    gt["group_ttest"] = {"n_high": int(m.group(1)), "high_mean": float(m.group(2)),
                         "n_low": int(m.group(3)), "low_mean": float(m.group(4)),
                         "diff": float(m.group(5)), "t": float(m.group(6)), "p": float(m.group(7))}
    for spec in res.index:
        if spec.startswith("P_placebo_"):
            gt["placebo"][spec.replace("P_placebo_", "")] = {"coef": res.loc[spec, "coef"], "p": res.loc[spec, "p"]}
    return gt


def compare(sub: dict, ref: dict, prefix: str, rows: list[dict]) -> None:
    for k, rv in ref.items():
        if k not in sub:
            rows.append({"item": f"{prefix}.{k}", "agent": None, "reference": rv, "ok": False, "note": "缺失"})
            continue
        av = sub[k]
        if isinstance(rv, (int,)) and k.startswith("n"):
            ok = int(av) == int(rv)
            rows.append({"item": f"{prefix}.{k}", "agent": av, "reference": rv, "ok": ok, "note": ""})
            continue
        av = float(av)
        rv = float(rv)
        if k == "t":
            ok = abs(av - rv) <= TOL_T
        elif k == "p":
            ok = abs(av - rv) <= TOL_P or abs(av - rv) / max(rv, 1e-6) <= 0.05
        elif k == "r2":
            ok = abs(av - rv) <= TOL_R2
        else:
            ok = abs(av - rv) <= TOL_COEF
        rows.append({"item": f"{prefix}.{k}", "agent": round(av, 5), "reference": round(rv, 5),
                     "ok": ok, "note": "" if ok else "超出容差"})


def verify_one(harness: str, gt: dict) -> list[dict]:
    fp = OUT / harness / "results.json"
    rows: list[dict] = []
    if not fp.exists():
        return [{"item": "results.json", "agent": None, "reference": str(fp), "ok": False, "note": "文件不存在"}]
    try:
        sub = json.loads(fp.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [{"item": "results.json", "agent": None, "reference": "JSON 可解析", "ok": False, "note": str(e)}]
    compare(sub.get("gpt4_main", {}), gt["gpt4_main"], "gpt4_main", rows)
    compare(sub.get("group_ttest", {}), gt["group_ttest"], "group_ttest", rows)
    compare(sub.get("chatgpt_main", {}), gt["chatgpt_main"], "chatgpt_main", rows)
    for d, ref in gt["placebo"].items():
        compare(sub.get("placebo", {}).get(d, {}), ref, f"placebo.{d}", rows)
    return rows


def main() -> int:
    targets = sys.argv[1:] or ["react", "plan_execute"]
    gt = ground_truth()
    lines = ["# 双 Harness 复现结果核对\n", "| harness | 检查项 | 通过 | 总项 | 结论 |\n|---|---:|---:|---:|---|\n"]
    all_ok = True
    for h in targets:
        rows = verify_one(h, gt)
        n_ok = sum(r["ok"] for r in rows)
        all_ok &= n_ok == len(rows)
        lines.append(f"| {h} | {n_ok}/{len(rows)} | {'一致' if n_ok == len(rows) else '不一致'} |\n")
        print(f"\n== {h}: {n_ok}/{len(rows)} 通过 ==")
        for r in rows:
            flag = "OK " if r["ok"] else "BAD"
            print(f"  [{flag}] {r['item']}: agent={r['agent']} ref={r['reference']} {r['note']}")
    report = OUT / "verification_report.md"
    report.write_text("".join(lines), encoding="utf-8")
    print(f"\n报告已写入 {report}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
