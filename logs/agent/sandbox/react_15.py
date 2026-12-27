import subprocess, sys
code = '''
import importlib.util, pandas as pd, numpy as np
spec = importlib.util.spec_from_file_location("rep", "agent/outputs/react/reproduce.py")
rep = importlib.util.module_from_spec(spec); spec.loader.exec_module(rep)
daily, idx, stocks, ind, ai = rep.load_raw()
u = rep.build_universe(stocks, ind)
print("universe", len(u))
# which universe symbols have no event-study row
ev = rep.event_study(daily, idx, "2023-03-15", set(u["symbol"]))
missing = set(u["symbol"]) - set(ev["symbol"])
print("missing from event study:", missing)
for s in missing:
    g = daily[daily["symbol"]==s]
    print(s, len(g), g["date"].min(), g["date"].max())
# ST check
print("ST names in universe:", u["name"].astype(str).str.contains("ST", case=False).sum())
print("金融行业 in universe:", (u["industry"]=="金融行业").sum())
'''
r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
print(r.stdout[-4000:]); print("ERR", r.stderr[-2000:])
