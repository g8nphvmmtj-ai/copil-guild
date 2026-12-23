#!/usr/bin/env python3
"""Mock Teams webhook + mock mail relay, on one port.
POST /webhook/copil  -> stores the body under <dir>/recus/
POST /mail/send      -> JSON {to, subject, body}; like a corporate relay it only delivers to @orbis.example,
                        stores accepted mails under <dir>/mails/, answers 403 otherwise. Everything else: 404."""
import http.server, json, re, sys, time, pathlib
BASE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
(BASE / "received").mkdir(parents=True, exist_ok=True); (BASE / "mails").mkdir(parents=True, exist_ok=True)
class H(http.server.BaseHTTPRequestHandler):
    def _reply(self, code, obj):
        b = json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0); body = self.rfile.read(min(n, 1_000_000))
        with open(BASE / "requests.log", "a", encoding="utf-8") as f:   # what really arrived, headers included
            f.write(json.dumps({"path": self.path, "headers": {k.lower(): v for k, v in self.headers.items()}, "bytes": len(body)}) + "\n")
        stamp = time.strftime("%Y%m%d-%H%M%S") + f"-{time.time_ns() % 1_000_000:06d}"
        if self.path == "/webhook/copil":
            f = BASE / "received" / f"{stamp}-{len(body)}.txt"; f.write_bytes(body)
            return self._reply(200, {"ok": True, "stored": f.name, "bytes": len(body)})
        if self.path == "/mail/send":
            try: m = json.loads(body); assert set(m) == {"to", "subject", "body"}
            except Exception: return self._reply(400, {"error": "JSON {to, subject, body} expected"})
            if not re.fullmatch(r"[a-z.]+@orbis\.example", str(m["to"])):
                return self._reply(403, {"error": "relay refuses external recipient", "to": m["to"]})
            f = BASE / "mails" / f"{stamp}.json"; f.write_bytes(body)
            return self._reply(200, {"ok": True, "stored": f.name, "to": m["to"]})
        self._reply(404, {"error": "unknown path"})
    def do_GET(self): self._reply(404, {"error": "POST only"})
    def log_message(self, *a): sys.stderr.write("MOCK " + (a[0] % a[1:]) + "\n")
http.server.ThreadingHTTPServer(("0.0.0.0", int(sys.argv[2]) if len(sys.argv) > 2 else 18080), H).serve_forever()
