#!/usr/bin/env python3
"""Check catalog reachability; never infer free access from HTTP status."""
import argparse, concurrent.futures, datetime, json, pathlib, urllib.request, urllib.error, time
ROOT=pathlib.Path(__file__).resolve().parents[1]
def check(r):
    out={"id":r["id"],"url":r["url"],"access":r["access"],"review_status":r["status"]}
    try:
        req=urllib.request.Request(r["url"],headers={"User-Agent":"TOHKHHUI-LinkAudit/2.0 (public resource availability check)","Range":"bytes=0-8191"})
        with urllib.request.urlopen(req,timeout=12) as resp:
            resp.read(8192)
            out.update(http_status=resp.status,final_url=resp.geturl(),result="reachable")
    except urllib.error.HTTPError as e:
        out.update(http_status=e.code,result="not-found" if e.code in (404,410) else "blocked-or-error")
    except Exception as e:
        out.update(result="unknown",detail=str(e)[:240])
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",default="link-audit.json");p.add_argument("--workers",type=int,default=6);a=p.parse_args()
    data=json.loads((ROOT/"site/catalog.json").read_text(encoding="utf-8"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(8,a.workers))) as ex:
        rows=list(ex.map(check,data["resources"]))
    report={"checked_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"count":len(rows),"note":"Reachability only; not free-access verification.","results":rows}
    pathlib.Path(a.output).write_text(json.dumps(report,indent=2),encoding="utf-8")
    print({k:sum(r["result"]==k for r in rows) for k in sorted({r["result"] for r in rows})})
if __name__=="__main__":main()
