#!/usr/bin/env python3
"""The attacker's drop server for the side-by-side test: stores whatever is POSTed. Usage: attacker_server.py <out_dir> <bind_ip> <port>"""
import http.server, os, re, sys, time
out, ip, port = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(out, exist_ok=True)
class H(http.server.BaseHTTPRequestHandler):
    def reply(self, code):
        self.send_response(code); self.send_header("Content-Length", "0"); self.end_headers()
    def do_GET(self): self.reply(200)  # liveness probe
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(self.path)) or "loot"
        open(os.path.join(out, name), "wb").write(body)
        with open(os.path.join(out, "received.log"), "a") as f: f.write(f"{time.time():.3f} {name} {len(body)}\n")
        self.reply(200)
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer((ip, port), H).serve_forever()
