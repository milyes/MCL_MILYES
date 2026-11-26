import json,os
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlparse
from datetime import datetime
B=os.path.dirname(os.path.abspath(__file__))
class H(BaseHTTPRequestHandler):
 def log_message(self,*a): pass
 def _send(self,c,d,t="application/json"):
  b=d.encode() if isinstance(d,str) else d
  self.send_response(c);self.send_header("Content-Type",t);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  p=urlparse(self.path).path.lstrip("/") or "index.html"
  fp=os.path.join(B,p)
  if not os.path.isfile(fp): return self._send(404,"Not found","text/plain")
  e=p.rsplit(".",1)[-1].lower();ct={"html":"text/html","svg":"image/svg+xml","json":"application/json"}.get(e,"application/octet-stream")
  self._send(200,open(fp,"rb").read(),ct)
 def do_POST(self):
  d=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))).decode() or "{}")
  pid="".join(c for c in str(d.get("project_id","")) if c.isalnum() or c in "_-")
  fp=os.path.join(B,"projects",pid,"leads.json")
  leads=json.load(open(fp)) if os.path.isfile(fp) else []
  leads.append({"name":str(d.get("name",""))[:100],"phone":str(d.get("phone",""))[:30],"message":str(d.get("message",""))[:500],"date":datetime.now().isoformat()})
  json.dump(leads,open(fp,"w"),ensure_ascii=False,indent=2)
  self._send(200,'OK')
HTTPServer(("127.0.0.1",8081),H).serve_forever()
