#!/bin/bash
set -e
cd "$(dirname "$0")/.."
python3 connectors/google-trends/trends_csv.py connectors/google-trends/sample.csv > /tmp/trends.json
python3 -c "import json;d=json.load(open('/tmp/trends.json'));assert d['summary']['roas calculator']['peak']==63;assert d['meta']['source'];print('trends OK')"
printf '%s\n%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | python3 mcp-server/server.py > /tmp/mcp.jsonl
python3 -c "import json;ls=[json.loads(l) for l in open('/tmp/mcp.jsonl')];assert len(ls[1]['result']['tools'])==4;print('mcp OK')"
echo "ALL CHECKS PASS"
