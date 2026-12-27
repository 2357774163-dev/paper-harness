import json, os
OUT = "agent/outputs/plan_execute/"
res = json.load(open(OUT+"results.json"))
s4 = json.load(open(OUT+"step4_results.json"))
s5 = json.load(open(OUT+"step5_results.json"))

print("== 与 step4/step5 结果一致性核对 ==")
print("gpt4_main 一致:", res["gpt4_main"] == s4["gpt4_main"])
print("group_ttest 一致:", res["group_ttest"] == s4["group_ttest"])
print("chatgpt_main 一致:", res["chatgpt_main"] == s5["chatgpt_main"])
print("placebo 一致:", res["placebo"] == s5["placebo"])

print("\n== results.json 结构校验 ==")
need = {"gpt4_main": ["n","coef","se","t","p","r2"],
        "group_ttest": ["n_high","n_low","high_mean","low_mean","diff","t","p"],
        "chatgpt_main": ["n","coef","se","t","p"]}
for k, cols in need.items():
    print(k, "字段齐全:", all(c in res[k] for c in cols), "| 值:", res[k])
print("placebo 日期:", list(res["placebo"].keys()))
print("placebo 字段齐全:", all(set(v)=={"coef","p"} for v in res["placebo"].values()))

print("\n== 输出文件清单 ==")
for f in sorted(os.listdir(OUT)):
    print(f"  {f:32s} {os.path.getsize(OUT+f):>10,} bytes")
