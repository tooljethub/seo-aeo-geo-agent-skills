#!/usr/bin/env python3
"""Google Trends CSV connector (no scraping, no keys).
Google Trends official API is closed alpha; pytrends archived/429-prone.
Safe route: user exports CSV from trends.google.com, this parses it.
Values are 0-100 RELATIVE interest, never absolute search volume.
Every figure carries source + timestamp badge.
"""
import csv, json, sys, datetime, pathlib

def parse(path):
    rows=[]; meta={"source":"Google Trends CSV export","file":str(path),
      "parsed_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
      "note":"0-100 relative interest, not absolute volume"}
    with open(path, newline='', encoding='utf-8-sig') as f:
        lines=[l for l in f if l.strip()]
    # Trends CSV: header rows then "Week,term" or "Day,term" then data
    start=next((i for i,l in enumerate(lines) if l.split(',')[0].strip() in ('Week','Day','Month')), None)
    if start is None: raise ValueError("No Week/Day/Month header found - not a Trends time-series CSV")
    reader=csv.reader(lines[start:])
    header=next(reader); terms=[h.strip() for h in header[1:]]
    for r in reader:
        if len(r)<2: continue
        vals={}
        for t,v in zip(terms,r[1:]):
            v=v.strip().replace('<1','0')
            vals[t]=int(v) if v.isdigit() else None
        rows.append({"date":r[0].strip(),"values":vals})
    summary={}
    for t in terms:
        vs=[r["values"][t] for r in rows if r["values"].get(t) is not None]
        if vs: summary[t]={"peak":max(vs),"latest":vs[-1],"avg":round(sum(vs)/len(vs),1),
          "direction":"rising" if vs[-1]>vs[0] else "falling" if vs[-1]<vs[0] else "flat"}
    return {"meta":meta,"terms":terms,"rows":rows,"summary":summary}

if __name__=="__main__":
    if len(sys.argv)<2: print("usage: trends_csv.py <export.csv>"); sys.exit(2)
    print(json.dumps(parse(sys.argv[1]),indent=2))
