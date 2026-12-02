"""Build data.json for the dashboard from the Google political ads transparency bundle.
1) python aggregate_creatives.py google-political-ads-creative-stats.csv creative_agg.json
2) python build_data.py creative_agg.json google-political-ads-advertiser-weekly-spend.csv google-political-ads-updated.csv data.json
"""
import json, sys, pandas as pd
d = json.load(open(sys.argv[1])); w = pd.read_csv(sys.argv[2])
RC = {'US':'USD','IN':'INR','AR':'ARS','AU':'AUD','BR':'BRL','GB':'GBP','MX':'MXN','IL':'ILS','NZ':'NZD','CL':'CLP','TW':'TWD','ZA':'ZAR'}
weekly = {}
for r, c in RC.items():
    s = w.groupby('Week_Start_Date')['Spend_' + c].sum(); s = s[s > 0]
    weekly[r] = [[k, int(v)] for k, v in s.items()]
upd = open(sys.argv[3]).read().split('\n')[1].strip()
names = {'US':'United States','IN':'India','AR':'Argentina','AU':'Australia','BR':'Brazil','GB':'United Kingdom','MX':'Mexico','IL':'Israel','NZ':'New Zealand','CL':'Chile','TW':'Taiwan','ZA':'South Africa'}
out = {'cols': d['cols'], 'rows': [r for r in d['rows'] if r[0] in RC], 'weekly': weekly, 'rc': RC, 'names': names, 'updated': upd, 'n_ads': sum(r[4] for r in d['rows'])}
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':'))
