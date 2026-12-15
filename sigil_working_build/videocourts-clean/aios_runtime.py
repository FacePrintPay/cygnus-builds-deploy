#!/usr/bin/env python3
"""Generated SigiL working runtime wrapper from deterministic codebase scan."""
import argparse
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST_PATH = os.path.join(HERE, "sigil_manifest.json")

def load_manifest():
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        return json.load(f)

def run_task(task_name: str, payload: dict) -> dict:
    m = load_manifest()
    matched = [c for c in m.get("capabilities", []) if task_name.lower() in c.lower()]
    return {
        "status": "ok",
        "module": m.get("module"),
        "source_path": m.get("source_path"),
        "task": task_name,
        "matched_capabilities": matched or m.get("capabilities", [])[:5],
        "payload": payload,
    }

class SigiLHandler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        raw = json.dumps(body, indent=2).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        m = load_manifest()
        if self.path == "/health":
            self._send(200, {"status": "healthy", "module": m.get("module"), "capabilities": m.get("capabilities", [])})
        elif self.path == "/manifest":
            self._send(200, m)
        else:
            self._send(404, {"error": "not_found", "path": self.path})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8") or "{}") if length else {}
        if self.path == "/run":
            self._send(200, run_task(body.get("task", "default"), body.get("payload", {})))
        else:
            self._send(404, {"error": "not_found", "path": self.path})

    def log_message(self, fmt, *args):
        return

def main():
    parser = argparse.ArgumentParser(description="SigiL generated module runtime")
    parser.add_argument("--serve", action="store_true", help="Run local HTTP runtime")
    parser.add_argument("--port", type=int, default=8090)
    parser.add_argument("--task", default="status", help="Run a single deterministic task")
    parser.add_argument("--payload", default="{}", help="JSON payload string")
    args = parser.parse_args()

    if args.serve:
        srv = ThreadingHTTPServer(("127.0.0.1", args.port), SigiLHandler)
        print(f"Serving {load_manifest().get('module')} on http://127.0.0.1:{args.port}")
        srv.serve_forever()
    else:
        print(json.dumps(run_task(args.task, json.loads(args.payload)), indent=2))

if __name__ == "__main__":
    main()
