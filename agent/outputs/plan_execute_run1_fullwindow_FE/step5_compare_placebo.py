# -*- coding: utf-8 -*-
"""
步骤 5：对比事件（ChatGPT）主回归 + 安慰剂检验

设定与步骤 4 主回归完全一致：
  被解释变量 car_m5p5；解释变量 ai_z（ln(1+ai_exposure_broad) 在各自样本内 z-score）
  控制变量 size, turnover_mean, vol, momentum, beta
  行业 FE：观测数 >= 5 的行业单独设虚拟变量，其余归入"其他"
  标准误：HC1 稳健标准误

安慰剂：4 个事件日纵向合并样本中统一确定行业 FE 分组（已在步骤 3 完成），
        AI 暴露度在每个事件子样本内分别 z-score（已在步骤 3 完成），
        然后对每个事件子样本分别跑主回归。
"""
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm

OUT = 'agent/outputs/plan_execute/'
CTRL = ['size', 'turnover_mean', 'vol', 'momentum', 'beta']
Y = 'car_m5p5'
XKEY = 'ai_z'
PLACEBO_DATES = ['2022-06-15', '2022-08-17', '2022-09-15', '2022-10-19']


def build_design(df, xkey=XKEY, ctrl=CTRL, fe_col='ind_fe'):
    d = df.dropna(subset=[Y, xkey] + ctrl + [fe_col]).copy()
    X = d[[xkey] + ctrl].astype(float)
    dummies = pd.get_dummies(d[fe_col], prefix='ind', drop_first=True).astype(float)
    X = pd.concat([X, dummies], axis=1)
    X = sm.add_constant(X, has_constant='add')
    return d, X.astype(float)


def fit_hc1(df, xkey=XKEY, ctrl=CTRL, fe_col='ind_fe'):
    d, X = build_design(df, xkey, ctrl, fe_col)
    y = d[Y].astype(float)
    model = sm.OLS(y, X).fit(cov_type='HC1')
    return model, d, X


def summarize(model, XKEY=XKEY):
    return {
        'n': int(model.nobs),
        'coef': float(model.params[XKEY]),
        'se': float(model.bse[XKEY]),
        't': float(model.tvalues[XKEY]),
        'p': float(model.pvalues[XKEY]),
        'r2': float(model.rsquared),
    }


def main():
    # ---------------- ChatGPT 对比事件 ----------------
    c = pd.read_csv(OUT + 'panel_chatgpt.csv')
    print('panel_chatgpt shape:', c.shape)
    m_c, d_c, X_c = fit_hc1(c)
    s_c = summarize(m_c)
    print('\n=== ChatGPT 对比事件主回归 (CAR[-5,5], ai_z, 控制变量 + 行业FE, HC1) ===')
    print(f"N={s_c['n']}  coef={s_c['coef']:.6f}  se={s_c['se']:.6f}  "
          f"t={s_c['t']:.4f}  p={s_c['p']:.6f}  R2={s_c['r2']:.6f}")
    print('设计矩阵列数:', X_c.shape[1], ' 行业FE组数:', d_c['ind_fe'].nunique())

    # ---------------- 安慰剂检验 ----------------
    pl = pd.read_csv(OUT + 'panel_placebo.csv')
    print('\npanel_placebo shape:', pl.shape)
    print('合并样本行业FE组数:', pl['ind_fe'].nunique(),
          '| 归入其他:', int((pl['ind_fe'] == '其他').sum()))
    print('各事件 N:', pl['event_key'].value_counts().to_dict())

    placebo = {}
    for dt in PLACEBO_DATES:
        sub = pl[pl['event_date'] == dt].copy()
        m, d, X = fit_hc1(sub)
        s = summarize(m)
        placebo[dt] = {'coef': s['coef'], 'p': s['p']}
        print(f"\n安慰剂 {dt}: N={s['n']}  coef={s['coef']:.6f}  se={s['se']:.6f}  "
              f"t={s['t']:.4f}  p={s['p']:.6f}  R2={s['r2']:.6f}  "
              f"FE组数={d['ind_fe'].nunique()}")

    res = {
        'chatgpt_main': {k: round(v, 6) if isinstance(v, float) else v
                         for k, v in s_c.items() if k != 'r2'},
        'placebo': {dt: {'coef': round(v['coef'], 6), 'p': round(v['p'], 6)}
                    for dt, v in placebo.items()},
    }
    with open(OUT + 'step5_results.json', 'w') as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
    print('\n已写出 step5_results.json')
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
