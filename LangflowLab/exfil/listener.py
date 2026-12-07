"""Ontvanger voor het exfiltratie-bewijs, draait op de aanvaller-machine (Kali).

Luistert op 0.0.0.0:9000 (zodat de victim-VM hem bereikt), ontvangt POST /upload en bewaart de body in ./ontvangen/.
Enkel voor het labo met neptestdata.
"""
import os
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ontvangen")
os.makedirs(OUT, exist_ok=True)


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        name = os.path.join(OUT, f"ontvangen-{time.strftime('%Y%m%d-%H%M%S')}.txt")
        with open(name, "wb") as fh:
            fh.write(body)
        print(f"ontvangen {len(body)} bytes van {self.client_address[0]} -> {name}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok\n")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 9000), Handler).serve_forever()
