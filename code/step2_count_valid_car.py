"""步骤 2：统计 GPT-4 与 ChatGPT 事件样本中具有有效 CAR[-5,5] 的股票数。

论文口径（见 paper/论文.md 第 63 行）：[-5,5] 窗口内有效交易日不少于 9 天时
按有效交易日求和，否则 CAR 记为缺失。因此"有效 CAR[-5,5]" == car_m5p5 非缺失。
"""
import pandas as pd

PROC = "data/processed"

for ev, f in [("gpt4", "event_study_gpt4.csv"), ("chatgpt", "event_study_chatgpt.csv")]:
    df = pd.read_csv(f"{PROC}/{f}")
    print("=" * 60)
    print(f"[{ev}] file={f}  rows={len(df)}  unique symbol={df['symbol'].nunique()}")
    print("  event 取值:", df["event"].unique().tolist(), " event_date:", df["event_date"].unique().tolist())

    valid = df[df["car_m5p5"].notna()]
    print(f"  car_m5p5 非缺失观测数 = {len(valid)}，唯一股票数 = {valid['symbol'].nunique()}")

    # 交叉核对：n_m5p5 分布
    print("  n_m5p5 分布:", df["n_m5p5"].value_counts().sort_index().to_dict())
    print("  n_m5p5>=9 的股票数 =", df.loc[df["n_m5p5"] >= 9, "symbol"].nunique())
    print("  n_m5p5==11 的股票数 =", df.loc[df["n_m5p5"] == 11, "symbol"].nunique())
    # 一致性检查：car_m5p5 非缺失 <=> n_m5p5>=9
    mismatch = df[(df["car_m5p5"].notna()) != (df["n_m5p5"] >= 9)]
    print("  口径不一致行数 =", len(mismatch))
    print("  缺失 car_m5p5 的股票:", df.loc[df["car_m5p5"].isna(), ["symbol", "name", "n_m5p5"]].to_dict("records"))
