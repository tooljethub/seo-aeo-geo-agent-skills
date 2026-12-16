# Google Trends CSV Connector
Official Trends API = closed alpha. Scraping/pytrends = archived, 429-prone, banned here.
Safe: export CSV at trends.google.com → `python3 trends_csv.py export.csv`
Output JSON: terms, rows, summary (peak/latest/avg/direction), source+timestamp badge.
Values 0–100 relative interest — never present as search volume. Cross-check Semrush KD/volume (owner account) before keyword decisions. Optional user-key vendor adapter later; alpha adapter when Google opens API.
