# -*- coding: utf-8 -*-
"""
步骤 4：GPT-4 主回归 + 分组 Welch t 检验
被解释变量: car_m5p5
解释变量: ai_z (ln(1+ai_exposure_broad) 在回归样本内 z-score)
控制变量: size, turnover_mean, vol, momentum, beta
固定效应: ind_fe (观测数>=5 的行业单独设虚拟变量, 其余归入"其他")
标准误: HC1 稳健标准误
"""
import json
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

OUT = 'agent/outputs/plan_execute/'
CTRL = ['size', 'turnover_mean', 'vol', 'momentum', 'beta']
Y = 'car_m5p5'
XKEY = 'ai_z'


def build_design(df, xkey=XKEY, ctrl=CTRL, fe_col='ind_fe'):
    """构造设计矩阵: 常数 + 解释变量 + 控制变量 + 行业虚拟变量(去掉基准组)"""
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


def main():
    df = pd.read_csv(OUT + 'panel_gpt4.csv')
    print('panel_gpt4 shape:', df.shape)

    model, d, X = fit_hc1(df)
    n = int(model.nobs)
    coef = float(model.params[XKEY])
    se = float(model.bse[XKEY])
    t = float(model.tvalues[XKEY])
    p = float(model.pvalues[XKEY])
    r2 = float(model.rsquared)
    print('\n=== GPT-4 主回归 (CAR[-5,5], ai_z, 控制变量 + 行业FE, HC1) ===')
    print(f'N={n}  coef={coef:.6f}  se={se:.6f}  t={t:.4f}  p={p:.6f}  R2={r2:.6f}')
    print('设计矩阵列数:', X.shape[1], ' 行业FE组数:', d['ind_fe'].nunique())
    print('\n完整系数表(前若干行):')
    tab = pd.DataFrame({'coef': model.params, 'se': model.bse,
                        't': model.tvalues, 'p': model.pvalues})
    print(tab.head(12).to_string())

    # ---- 分组 Welch t 检验: 按未标准化 ln_ai_broad 中位数分高低 ----
    med = d['ln_ai_broad'].median()
    high = d.loc[d['ln_ai_broad'] > med, Y]
    low = d.loc[d['ln_ai_broad'] <= med, Y]
    # 若中位数处有并列, 用 >= 与 < 的划分方式检查
    print('\n中位数 =', med, ' 高组 n=', len(high), ' 低组 n=', len(low))
    tt = stats.ttest_ind(high, low, equal_var=False)
    diff = high.mean() - low.mean()
    print('=== 分组 Welch t 检验 ===')
    print(f'n_high={len(high)} n_low={len(low)} high_mean={high.mean():.6f} '
          f'low_mean={low.mean():.6f} diff={diff:.6f} t={tt.statistic:.4f} p={tt.pvalue:.6f}')

    res = {
        'gpt4_main': {'n': n, 'coef': round(coef, 6), 'se': round(se, 6),
                      't': round(t, 6), 'p': round(p, 6), 'r2': round(r2, 6)},
        'group_ttest': {'n_high': int(len(high)), 'n_low': int(len(low)),
                        'high_mean': round(float(high.mean()), 6),
                        'low_mean': round(float(low.mean()), 6),
                        'diff': round(float(diff), 6),
                        't': round(float(tt.statistic), 6),
                        'p': round(float(tt.pvalue), 6)},
    }
    with open(OUT + 'step4_results.json', 'w') as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
    print('\n已写出 step4_results.json')
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
