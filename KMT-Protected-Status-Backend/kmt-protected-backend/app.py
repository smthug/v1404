#!/usr/bin/env python3
"""KMT read-only status API. No PS4 command/payload endpoints are exposed."""
import json
import os
import hmac
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

STARTED = time.time()
PORT = int(os.environ.get("PORT", "10000"))
API_TOKEN = os.environ.get("KMT_STATUS_TOKEN", "")
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "https://v1404.onrender.com").rstrip("/")

def response(handler, code, payload, origin=None):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    handler.send_response(code)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Cache-Control", "no-store")
    handler.send_header("X-Content-Type-Options", "nosniff")
    if origin == ALLOWED_ORIGIN:
        handler.send_header("Access-Control-Allow-Origin", ALLOWED_ORIGIN)
        handler.send_header("Vary", "Origin")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)

class Handler(BaseHTTPRequestHandler):
    server_version = "KMTStatusAPI/1.0"

    def do_OPTIONS(self):
        origin = self.headers.get("Origin", "")
        if origin != ALLOWED_ORIGIN:
            return response(self, 403, {"error": "origin_not_allowed"})
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", ALLOWED_ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
        self.send_header("Access-Control-Max-Age", "600")
        self.send_header("Vary", "Origin")
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path
        origin = self.headers.get("Origin", "")
        if path == "/health":
            return response(self, 200, {"service": "kmt-status-api", "status": "online"}, origin)
        if path == "/api/status":
            if not API_TOKEN:
                return response(self, 503, {"error": "status_api_not_configured"}, origin)
            supplied = self.headers.get("Authorization", "")
            expected = "Bearer " + API_TOKEN
            if not hmac.compare_digest(supplied, expected):
                return response(self, 401, {"error": "unauthorized"}, origin)
            return response(self, 200, {
                "service": {"status": "online", "uptime_seconds": int(time.time() - STARTED)},
                "ps4_host": {
                    "status": "not_connected",
                    "message": "No PS4 device is connected to this status-only backend."
                },
                "capabilities": {
                    "read_only_status": True,
                    "remote_commands": False,
                    "payload_execution": False
                }
            }, origin)
        return response(self, 404, {"error": "not_found"}, origin)

    def log_message(self, fmt, *args):
        # Avoid logging authorization headers or request secrets.
        print("%s - %s" % (self.client_address[0], fmt % args))

if __name__ == "__main__":
    print("KMT Status API listening on 0.0.0.0:%s" % PORT)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
