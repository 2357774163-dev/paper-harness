import pandas as pd, numpy as np
ai = pd.read_csv('data/processed/ai_exposure.csv')
ai_ok = ai[ai['status']=='ok']
im = pd.read_csv('data/raw/industry_map.csv')
m = ai_ok.merge(im, on='symbol', how='left')
print('industry notna:', m['industry'].notna().sum(), 'of', len(m))
print('broad notna:', m['ai_exposure_broad'].notna().sum())
print('both:', (m['industry'].notna() & m['ai_exposure_broad'].notna()).sum())
print('industry notna & broad notna & core notna:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna()).sum())
print('industry notna & broad notna & core notna & total_chars>0:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna() & (m['total_chars']>0)).sum())
print('industry notna & broad notna & core notna & total_chars>0 & pages>0:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna() & (m['total_chars']>0) & (m['pages']>0)).sum())
print('industry notna & broad notna & core notna & total_chars>0 & pages>0 & ann_date notna:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna() & (m['total_chars']>0) & (m['pages']>0) & m['ann_date'].notna()).sum())
print('industry notna & broad notna & core notna & total_chars>0 & pages>0 & ann_date notna & ai_broad_count>0:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna() & (m['total_chars']>0) & (m['pages']>0) & m['ann_date'].notna() & (m['ai_broad_count']>0)).sum())
print('industry notna & broad notna & core notna & total_chars>0 & pages>0 & ann_date notna & ai_broad_count>0 & ai_core_count>0:', (m['industry'].notna() & m['ai_exposure_broad'].notna() & m['ai_exposure'].notna() & (m['total_chars']>0) & (m['pages']>0) & m['ann_date'].notna() & (m['ai_broad_count']>0) & (m['ai_core_count']>0)).sum())
