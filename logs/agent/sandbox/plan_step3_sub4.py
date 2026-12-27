import pandas as pd, numpy as np
d = pd.read_csv("data/processed/event_study_gpt4.csv")
r = pd.read_csv("data/processed/regression_results.csv")
print(r.columns.tolist())
print(r.head(20).to_string())
