#!/usr/bin/env python3
"""Opt-in Pinterest v5 publisher. One Pin per run, unique slugs only."""
import argparse,base64,json,os,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlparse,urlencode
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
R=Path(__file__).resolve().parents[1]
STATE=R/"data/published.json"
def valid_site(s):
 p=urlparse(s)
 return p.scheme=="https" and bool(p.netloc) and p.netloc not in ("example.com","your-site.netlify.app","localhost")
def next_item(items,done):return next((i for i in items if i["slug"] not in done),None)
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--live",action="store_true");a=ap.parse_args()
 pins=json.loads((R/"data/pins.json").read_text(encoding="utf-8"))
 done=json.loads(STATE.read_text(encoding="utf-8"))
 item=next_item(pins,done)
 if not item:print("All original Pins already published; stopping.");return 0
 if not a.live:print("Dry run:",item["slug"]);return 0
 if os.getenv("DESKLOOM_LEGAL_APPROVED")!="true":
  print("Safe stop: legal review pending.");return 0
 site=os.getenv("DESKLOOM_SITE_URL","").strip().rstrip("/")
 if not valid_site(site):print("Safe stop: verified HTTPS site missing.");return 0
 token=os.getenv("PINTEREST_ACCESS_TOKEN","");board=os.getenv("PINTEREST_BOARD_ID","")
 if not token or not board.isdigit():
  print("Safe stop: official Pinterest API credentials missing.");return 0
 subprocess.run([sys.executable,str(R/"scripts/render_pins.py"),"--slug",item["slug"]],check=True)
 data=base64.b64encode((R/"generated_pins"/(item["slug"]+".png")).read_bytes()).decode()
 url=site+"/?"+urlencode({"guide":item["slug"],"utm_source":"pinterest","utm_medium":"organic"})
 body={"board_id":board,"title":item["title"][:100],"description":item["description"][:800],
       "alt_text":item["subtitle"],"link":url,
       "media_source":{"source_type":"image_base64","content_type":"image/png","data":data}}
 req=Request("https://api.pinterest.com/v5/pins",method="POST",
             headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"},
             data=json.dumps(body).encode("utf-8"))
 try:
  with urlopen(req,timeout=40) as res:result=json.loads(res.read().decode())
 except (HTTPError,URLError) as exc:
  print("Publishing failed; state unchanged. HTTP/network error.",file=sys.stderr);return 1
 id=result.get("id")
 if not id:
  print("No ID returned; verify Pinterest account before retrying.",file=sys.stderr);return 1
 done[item["slug"]]={"id":str(id),"at":datetime.now(timezone.utc).isoformat()}
 STATE.write_text(json.dumps(done,indent=2)+"\n",encoding="utf-8")
 print("Published one original Pin:",item["slug"]);return 0
if __name__=="__main__":raise SystemExit(main())
