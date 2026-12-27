import subprocess, sys
code = '''
import sys
sys.path.insert(0, "agent/outputs/react")
import importlib.util
spec = importlib.util.spec_from_file_location("rep", "agent/outputs/react/reproduce.py")
rep = importlib.util.module_from_spec(spec); spec.loader.exec_module(rep)
import pandas as pd, numpy as np
daily, idx, stocks, ind, ai = rep.load_raw()
u = rep.build_universe(stocks, ind)
print("universe", len(u))
ev = rep.event_study(daily, idx, "2022-11-30", set(u["symbol"]))
p = rep.build_panel(ev, ai, ind)
print("chatgpt panel", len(p), "car_m5p5 notna", p["car_m5p5"].notna().sum())
print(p[p["car_m5p5"].isna()][["symbol","n_m5p5","n_est"]].to_string())
ev2 = rep.event_study(daily, idx, "2023-03-15", set(u["symbol"]))
p2 = rep.build_panel(ev2, ai, ind)
print("gpt4 panel", len(p2), "car_m5p5 notna", p2["car_m5p5"].notna().sum())
'''
r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
print(r.stdout[-4000:]); print("ERR", r.stderr[-2000:])
