import re
p = "agent/outputs/plan_execute/step3_car.py"
s = open(p).read()
s = s.replace('daily["ret"] = daily.groupby("symbol")["close"].astype(float).pct_change()',
              'daily["close"] = daily["close"].astype(float)\ndaily["ret"] = daily.groupby("symbol")["close"].pct_change()')
open(p, "w").write(s)
print("patched")
