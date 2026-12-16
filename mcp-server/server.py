#!/usr/bin/env python3
"""MCP server skeleton (stdio JSON-RPC 2.0, no keys, read-only tools).
Tools: search_tools, list_tool_hubs, trends_summary (CSV path), score_report (placeholder honest).
Compatible shape for Muse/GPT/Gemini/Claude MCP clients; extend execute() with WP REST + approval for writes.
"""
import json, sys, urllib.request, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"connectors"/"google-trends"))
TOOLS=[
 {"name":"search_tools","description":"Search ToolJet Hub 200 calculators by keyword","inputSchema":{"type":"object","properties":{"query":{"type":"string"}},"required":["query"]}},
 {"name":"list_tool_hubs","description":"List 12 calculator hubs","inputSchema":{"type":"object","properties":{}}},
 {"name":"trends_summary","description":"Parse a Google Trends CSV export (0-100 relative)","inputSchema":{"type":"object","properties":{"csv_path":{"type":"string"}},"required":["csv_path"]}},
 {"name":"score_report","description":"13-module /100 score report placeholder - connect WP plugin REST","inputSchema":{"type":"object","properties":{"site":{"type":"string"}},"required":["site"]}},
]
def registry():
    with urllib.request.urlopen("https://tooljethub.com/tools-registry.json",timeout=15) as r:
        return json.load(r)
def call(name,args):
    if name=="search_tools":
        q=args["query"].lower(); data=registry(); tools=data.get("tools",data if isinstance(data,list) else [])
        hits=[t for t in tools if q in json.dumps(t).lower()][:10]
        return {"matches":hits,"count":len(hits)}
    if name=="list_tool_hubs":
        data=registry(); tools=data.get("tools",[])
        hubs={}
        for t in tools: hubs[t.get("category","?")]=hubs.get(t.get("category","?"),0)+1
        return {"hubs":hubs,"total":sum(hubs.values())}
    if name=="trends_summary":
        from trends_csv import parse; return parse(args["csv_path"])
    if name=="score_report":
        return {"site":args["site"],"status":"placeholder","note":"Connect WordPress plugin REST /report with owner approval; no fake scores"}
    raise ValueError(f"unknown tool {name}")
def main():
    for line in sys.stdin:
        if not line.strip(): continue
        req=json.loads(line); mid=req.get("id"); method=req.get("method","")
        try:
            if method=="initialize": result={"protocolVersion":"2024-11-05","serverInfo":{"name":"seo-aeo-geo-agent","version":"0.5.0"},"capabilities":{"tools":{}}}
            elif method=="tools/list": result={"tools":TOOLS}
            elif method=="tools/call":
                p=req["params"]; out=call(p["name"],p.get("arguments",{}))
                result={"content":[{"type":"text","text":json.dumps(out)}],"structuredContent":out}
            else: result={}
            print(json.dumps({"jsonrpc":"2.0","id":mid,"result":result}),flush=True)
        except Exception as e:
            print(json.dumps({"jsonrpc":"2.0","id":mid,"error":{"code":-32000,"message":str(e)}}),flush=True)
if __name__=="__main__": main()
