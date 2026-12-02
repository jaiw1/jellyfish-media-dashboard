# Open ad data dashboard (public data)

An interactive media-analytics dashboard on Google's public **political ads transparency** data (Google Ads Transparency, election ads): spend, impressions, estimated CPM, format mix and targeting across 12 regions since 2018, with filters and a written note on data sources, collection, schema and visual design.

Live page: https://jaiw1.github.io/jellyfish-media-dashboard/

## Rebuild
1. Download https://storage.googleapis.com/political-csv/google-political-ads-transparency-bundle.zip and unzip.
2. `python aggregate_creatives.py google-political-ads-creative-stats.csv creative_agg.json`
3. `python build_data.py creative_agg.json google-political-ads-advertiser-weekly-spend.csv google-political-ads-updated.csv data.json`
4. Inject `data.json` into `template.html` (replace `/*DATA*/null`) to produce `index.html`.

Election ads only; spend and impressions are published by Google as ranges, so KPIs are midpoint estimates with ranges shown. Not Jellyfish or client data.
