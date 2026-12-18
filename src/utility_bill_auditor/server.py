
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from .core import analyze,DEMO
from .web import PAGE
PORT=15820
class H(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json"):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code);self.send_header("Content-Type",ctype);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1582","porta":PORT}))
        elif self.path=="/api/demo": self._send(200,json.dumps(analyze(DEMO)))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/audit": return self._send(404,json.dumps({"error":"not found"}))
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
            self._send(200,json.dumps(analyze(data["bills"])))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
    def log_message(self,*a): pass
def serve(port=PORT):
    print(f"ARA 1582 at http://127.0.0.1:{port}")
    HTTPServer(("127.0.0.1",port),H).serve_forever()
