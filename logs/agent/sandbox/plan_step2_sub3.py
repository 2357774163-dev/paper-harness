import pandas as pd
c = pd.read_csv("data/processed/table_correlation.csv", index_col=0)
print(c.round(3).to_string())
print()
print("CAR[-5,5] vs 宽口径:", c.loc["CAR[-5,5]","AI暴露度-宽口径(每万字)"])
print("CAR[-5,5] vs 核心:", c.loc["CAR[-5,5]","AI暴露度-核心(每万字)"])
