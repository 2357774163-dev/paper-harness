
import pandas as pd, numpy as np
from pathlib import Path
PROC=Path("data/processed"); RAW=Path("data/raw")
res=pd.read_csv(PROC/"regression_results.csv")
print(res[["spec","dep","key","fe","n","coef","t","p"]].to_string())
# 安慰剂合并样本分组
plac=pd.read_csv(PROC/"event_study_placebo.csv")
ai=pd.read_csv(PROC/"ai_exposure.csv"); ai=ai[ai["status"]=="ok"]
ind=pd.read_csv(RAW/"industry_map.csv")
CONTROLS=["size","turnover","vol","momentum","beta"]
plac=plac.merge(ai[["symbol","ai_exposure","ai_exposure_broad"]],on="symbol",how="inner").merge(ind,on="symbol",how="left")
plac["industry"]=plac["industry"].fillna("未知")
plac["ai_broad_log"]=np.log1p(plac["ai_exposure_broad"])
plac["ai_broad_z"]=plac.groupby("event")["ai_broad_log"].transform(lambda s:(s-s.mean())/s.std(ddof=1))
plac=plac.dropna(subset=CONTROLS+["ai_broad_z"]).copy()
print("安慰剂合并样本 N =", len(plac), "事件数", plac["event"].nunique())
vc=plac["industry"].value_counts()
top=vc[vc>=5].index.tolist()
print("合并样本 >=5 行业数 =", len(top))
print("合并样本 <5 被并入其他的行业:", sorted(set(vc[vc<5].index)))
plac["ind_grp"]=np.where(plac["industry"].isin(top), plac["industry"], "其他")
print("其他组观测 =", int((plac["ind_grp"]=="其他").sum()))
