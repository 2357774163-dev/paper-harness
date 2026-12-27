import pandas as pd, numpy as np
OUT="agent/outputs/plan_execute"
for k in ["gpt4","chatgpt","placebo_1","placebo_2","placebo_3","placebo_4"]:
    d = pd.read_csv(f"{OUT}/car_{k}.csv", index_col=0)
    print(k, "n_est>=120:", (d["n_est"]>=120).sum(), "| n_est min/med:", d["n_est"].min(), d["n_est"].median(),
          "| beta mean %.4f"%d["beta"].mean(), "| alpha mean %.6f"%d["alpha"].mean(),
          "| CAR[-5,5] mean %.6f"%d["car_m5p5"].mean(), "| CAR[-1,1] mean %.6f"%d["car_m1p1"].mean(),
          "| CAR[-10,10] mean %.6f"%d["car_m10p10"].mean())
