"""Loopback-only application. Uploaded workbooks are processed in a temporary directory."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit,parse_qs
from pathlib import Path
from tempfile import TemporaryDirectory
from advanced import discover,convert_advanced,forecast
import json,sys,mimetypes,webbrowser
ROOT=Path(__file__).resolve().parent
PORT=8765
STATIC={'index.html','pilot.js','studio.html','portfolio.html','daily.html','advanced.js','daily.js','portfolio.js'}
class Handler(BaseHTTPRequestHandler):
 def send(self,body,status=200,typ='application/json'):
  self.send_response(status);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(body)
 def obj(self,x,status=200):self.send(json.dumps(x,ensure_ascii=False).encode(),status)
 def allowed(self):return self.headers.get('Host') in (f'127.0.0.1:{PORT}',f'localhost:{PORT}') and self.headers.get('Origin') in (None,f'http://127.0.0.1:{PORT}',f'http://localhost:{PORT}')
 def do_GET(self):
  if not self.allowed():return self.obj({'error':'Local access only'},403)
  name=urlsplit(self.path).path.lstrip('/') or 'studio.html'
  if name not in STATIC:return self.obj({'error':'Not found'},404)
  self.send((ROOT/name).read_bytes(),typ=mimetypes.guess_type(name)[0] or 'text/plain')
 def do_POST(self):
  try:
   if not self.allowed() or self.headers.get('X-Supply-Risk')!='local':return self.obj({'error':'Local access only'},403)
   u=urlsplit(self.path);a=parse_qs(u.query);get=lambda k:a[k][0]
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=60*1024*1024:raise ValueError('Workbook must be 1 byte to 60 MB')
   with TemporaryDirectory() as d:
    p=Path(d)/'workbook.xlsx';p.write_bytes(self.rfile.read(n))
    if u.path=='/discover':result=discover(p)
    elif u.path=='/convert':result=convert_advanced(p,get('sheet'),get('mode'),get('start'),int(get('days')))
    elif u.path=='/forecast':result=forecast(p,get('sheet'),get('start'),get('end'))
    else:return self.obj({'error':'Not found'},404)
   self.obj(result)
  except Exception as e:self.obj({'error':str(e)},400)
if __name__=='__main__':
 server=ThreadingHTTPServer(('127.0.0.1',PORT),Handler);print(f'Open http://127.0.0.1:{PORT} ; Ctrl+C to stop',flush=True)
 if '--no-browser' not in sys.argv:webbrowser.open(f'http://127.0.0.1:{PORT}')
 server.serve_forever()
