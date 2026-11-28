import unittest, json, subprocess, sys, threading
from urllib.request import urlopen, Request
from app import Handler, HTTPServer, run
from domain import EXAMPLES
class Smoke(unittest.TestCase):
    def test_examples(self):
        for op,data in EXAMPLES.items():
            with self.subTest(op=op):
                expected=run(op,data)
                result=subprocess.check_output([sys.executable,"app.py","demo",op],text=True)
                self.assertEqual(json.loads(result),expected)
    def test_http(self):
        server=HTTPServer(("127.0.0.1",0),Handler)
        t=threading.Thread(target=server.serve_forever,daemon=True); t.start()
        try:
            base="http://127.0.0.1:"+str(server.server_port)
            self.assertEqual(json.load(urlopen(base+"/health"))["status"],"ok")
            for op,data in EXAMPLES.items():
                req=Request(base+"/v1/"+op,data=json.dumps(data).encode(),headers={"Content-Type":"application/json"})
                self.assertEqual(json.load(urlopen(req)),run(op,data))
        finally: server.shutdown(); server.server_close(); t.join()
    def test_unknown(self):
        with self.assertRaises(ValueError): run("invalid",{})
if __name__=="__main__": unittest.main()
