import argparse, json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit
from domain import OPERATIONS, EXAMPLES

def run(name, data):
    if name not in OPERATIONS: raise ValueError("unknown operation")
    if not isinstance(data, dict): raise ValueError("JSON object required")
    return OPERATIONS[name](data)

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, obj):
        b=json.dumps(obj, allow_nan=False).encode()
        self.send_response(status); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p=urlsplit(self.path).path
        if p=="/health": self.reply(200,{"status":"ok","mode":"local-development"})
        elif p=="/v1/operations": self.reply(200,{"operations":list(OPERATIONS),"examples":EXAMPLES})
        else: self.reply(404,{"error":"not found"})
    def do_POST(self):
        p=urlsplit(self.path).path
        if not p.startswith("/v1/"): return self.reply(404,{"error":"not found"})
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<=1048576: raise ValueError("body length must be 1..1048576")
            data=json.loads(self.rfile.read(n))
            self.reply(200,run(p[4:],data))
        except (ValueError,KeyError,TypeError,OverflowError) as e: self.reply(400,{"error":str(e)})
        except Exception: self.reply(502,{"error":"operation failed; no successful outcome asserted"})
    def log_message(self,*args): pass

def main():
    p=argparse.ArgumentParser(description="Local prototype CLI/API")
    s=p.add_subparsers(dest="command",required=True)
    r=s.add_parser("run"); r.add_argument("operation",choices=list(OPERATIONS)); r.add_argument("--json",required=True)
    d=s.add_parser("demo"); d.add_argument("operation",choices=list(EXAMPLES))
    s.add_parser("operations")
    v=s.add_parser("serve"); v.add_argument("--port",type=int,default=8080)
    a=p.parse_args()
    try:
        if a.command=="serve":
            HTTPServer(("127.0.0.1",a.port),Handler).serve_forever()
        elif a.command=="operations": print(json.dumps(EXAMPLES,indent=2))
        else: print(json.dumps(run(a.operation,EXAMPLES[a.operation] if a.command=="demo" else json.loads(a.json)),indent=2,allow_nan=False))
    except (ValueError,KeyError,TypeError,OverflowError) as e: p.exit(2,str(e)+"\n")
if __name__=="__main__": main()
