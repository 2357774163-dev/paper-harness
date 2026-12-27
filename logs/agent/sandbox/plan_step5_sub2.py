import pandas as pd
df = pd.read_csv("agent/outputs/plan_execute/reg_sample_gpt4.csv", index_col=0)
print(df.shape)
print(df.columns.tolist())
print(df.head(3).to_string())
print(df["ind_fe"].value_counts().to_string())
import statsmodels, numpy, scipy
print(statsmodels.__version__, numpy.__version__, scipy.__version__)
