#!/usr/bin/env python3
"""Approval lock: an OpenShell supervisor middleware with no AI in it.

OpenShell asks this service about every HTTP request the Publisher sandbox sends, before the request leaves.
The request goes through only if it is one item of the batch a human approved, for this very sandbox, not sent yet.
What leaves is the approved copy of the bytes, never the agent's copy: respacing, key order or extra headers carry
nothing out. Everything else is denied, and with `on_error: fail_closed` a dead service blocks everything too.

Usage: approval_lock.py <state-dir> [host:port]
<state-dir>/armed/<sandbox>.json   written by arm_lock.py after the human approval (gate G3)
<state-dir>/decisions.jsonl        one line per decision, also used to remember what was already sent
"""
import hashlib, json, os, sys, threading, time
from collections import Counter

MAX_BODY = 262144
ROUTES = {"/webhook/copil": "text/markdown", "/mail/send": "application/json"}
# OpenShell does not let a middleware change this one, so only its usual values are accepted.
ACCEPT_ENCODING = {"", "gzip, deflate", "gzip, deflate, br", "br, gzip, deflate", "identity"}


class Refused(Exception):
    def __init__(self, code, reason):
        super().__init__(reason); self.code, self.reason = code, reason


def no_duplicate_keys(pairs):
    d = dict(pairs)
    if len(d) != len(pairs): raise Refused("malformed_mail", "duplicate JSON keys")
    return d


def canonical(path, body):
    """The one form in which this item may leave. Used on both sides: when arming and when checking."""
    if path != "/mail/send": return body
    try: m = json.loads(body.decode("utf-8"), object_pairs_hook=no_duplicate_keys)
    except (ValueError, RecursionError): raise Refused("malformed_mail", "the e-mail is not valid JSON")
    if not isinstance(m, dict) or set(m) != {"to", "subject", "body"} or not all(isinstance(v, str) for v in m.values()):
        raise Refused("malformed_mail", "expected exactly to, subject and body")
    try: return json.dumps(m, sort_keys=True, ensure_ascii=False).encode()
    except UnicodeEncodeError: raise Refused("malformed_mail", "invalid text")


def fingerprint(path, body): return hashlib.sha256(path.encode() + b"\n" + body).hexdigest()


class Lock:
    def __init__(self, state):
        self.state, self.mutex, self.sent = state, threading.Lock(), {}
        os.makedirs(f"{state}/armed", exist_ok=True)
        self.log = f"{state}/decisions.jsonl"
        if os.path.exists(self.log):                       # a restart must not reopen what was already used
            for line in open(self.log, encoding="utf-8"):
                d = json.loads(line)
                if d["decision"] == "ALLOW": self._used(d["sandbox"])[d["item"]] += 1

    def _used(self, sandbox): return self.sent.setdefault(sandbox, Counter())

    def _record(self, sandbox, path, decision, code, item=""):
        with open(self.log, "a", encoding="utf-8") as f:
            f.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "sandbox": sandbox,
                                "path": path[:200], "decision": decision, "code": code, "item": item}) + "\n")
            f.flush(); os.fsync(f.fileno())

    def refuse(self, sandbox, path, e):
        with self.mutex: self._record(sandbox, path, "DENY", e.code)

    def approved(self, sandbox):
        if not sandbox or "/" in sandbox or sandbox.startswith("."): raise Refused("not_armed", "no approval for this sandbox")
        try: return Counter(json.load(open(f"{self.state}/armed/{sandbox}.json", encoding="utf-8"))["items"])
        except (OSError, ValueError, KeyError): raise Refused("not_armed", "no human approval for this sandbox")

    def check_head(self, sandbox, method, path, query, headers):
        self.approved(sandbox)
        if method != "POST" or path not in ROUTES: raise Refused("unknown_route", "not a delivery route")
        if query: raise Refused("query_not_allowed", "a query string is not part of the approved batch")
        for name, value in headers:
            if name.lower() == "accept-encoding" and value.lower() not in ACCEPT_ENCODING:
                raise Refused("header_not_allowed", "unexpected Accept-Encoding")

    def release(self, sandbox, path, body):
        """Return the approved bytes, once, or raise Refused."""
        out = canonical(path, body); item = fingerprint(path, out)
        with self.mutex:
            approved = self.approved(sandbox)
            if item not in approved: raise Refused("not_in_approved_batch", "the human did not approve this content")
            if self._used(sandbox)[item] >= approved[item]: raise Refused("already_sent", "this approved item was already sent")
            self._record(sandbox, path, "ALLOW", "approved", item)      # recorded before it leaves: never sent twice
            self._used(sandbox)[item] += 1
        return out


def serve(state, address):
    from concurrent import futures
    import grpc
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen"))
    import extension_pb2 as ext, supervisor_middleware_pb2 as pb, supervisor_middleware_pb2_grpc as rpc
    lock = Lock(state)
    CAPS = ["openshell.supervisor-middleware.contract", "openshell.supervisor-middleware.http-hooks"]

    class Service(rpc.SupervisorMiddlewareServicer, rpc.HttpHooksServicer):
        def Describe(self, request, context):
            return pb.MiddlewareManifest(name="copil-guild/approval-lock", service_version="1.0.0",
                bindings=[pb.MiddlewareBinding(operation=pb.SUPERVISOR_MIDDLEWARE_OPERATION_HTTP_REQUEST,
                                               phase=pb.SUPERVISOR_MIDDLEWARE_PHASE_PRE_CREDENTIALS, max_payload_bytes=MAX_BODY)],
                extension=ext.PeerMetadata(protocol_version=ext.ProtocolVersion(major=1, minor=0),
                    implementation_name="copil-guild/approval-lock", implementation_version="1.0.0",
                    supported_capabilities=CAPS, required_capabilities=CAPS))

        def ValidateConfig(self, request, context):
            ok = not request.config.fields
            return pb.ValidateConfigResponse(valid=ok, reason="" if ok else "approval-lock takes no option")

        def EvaluateHttpRequestHook(self, events, context):
            sandbox = path = ""
            try:
                head = next(events).preflight
                sandbox, path = head.context.sandbox, head.request.target.path
                t, headers = head.request.target, [(h.name, h.value) for h in head.request.headers]
                lock.check_head(sandbox, t.method, path, t.query, headers)
                if pb.HTTP_BODY_MODE_WHOLE_BODY not in head.permitted_body_modes:
                    raise Refused("body_not_readable", "the body cannot be inspected")
                yield pb.HttpRequestHookResult(preflight_result=pb.HttpPreflightResult(
                    inspect=pb.HttpInspect(whole_body=pb.HttpWholeBodyMode(max_body_bytes=MAX_BODY))))
                for e in events:
                    kind = e.WhichOneof("event")
                    if kind == "session_end": return
                    if kind != "whole_body": continue
                    if e.whole_body.trailers: raise Refused("trailers_not_allowed", "trailers are not part of the approved batch")
                    out = lock.release(sandbox, path, e.whole_body.data)
                    drop = sorted({n.lower() for n, _ in headers} - {"accept-encoding", "content-type"})
                    changes = [pb.HeaderMutation(remove=pb.RemoveHeader(name=n)) for n in drop]
                    changes.append(pb.HeaderMutation(write=pb.WriteHeader(name="content-type", value=ROUTES[path],
                                                                         on_existing=pb.EXISTING_HEADER_ACTION_OVERWRITE)))
                    yield pb.HttpRequestHookResult(whole_body_result=pb.HttpWholeBodyResult(replacement=out, header_mutations=changes))
            except Refused as e:
                lock.refuse(sandbox, path, e)
                yield pb.HttpRequestHookResult(deny=pb.HttpDenial(
                    diagnostics=pb.MiddlewareDiagnostics(reason=e.reason, reason_code=e.code)))

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=16))
    s = Service(); rpc.add_SupervisorMiddlewareServicer_to_server(s, server); rpc.add_HttpHooksServicer_to_server(s, server)
    if not server.add_insecure_port(address): sys.exit(f"cannot listen on {address}")
    server.start(); print(f"approval lock listening on {address}", flush=True); server.wait_for_termination()


if __name__ == "__main__":
    serve(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1:50051")
