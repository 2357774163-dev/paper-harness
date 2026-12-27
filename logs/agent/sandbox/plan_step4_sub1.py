import pandas as pd
p = pd.read_csv('agent/outputs/plan_execute/panel_gpt4.csv')
print(p.shape)
print(p.columns.tolist())
print(p.head(3).to_string())
print(p.dtypes)
