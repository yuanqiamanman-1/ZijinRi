"""Serve only the local tour, never the repository or the source project."""
import argparse
import os
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
PAGES = {"index.html", "credits.txt", "viewer.css", "zijin.js"}
ASSETS = {".glb", ".jpg", ".png", ".hdr", ".json", ".bin"}

class Tour(SimpleHTTPRequestHandler):
    extensions_map = dict(SimpleHTTPRequestHandler.extensions_map, **{
        ".js": "text/javascript", ".glb": "model/gltf-binary",
        ".hdr": "image/vnd.radiance", ".bin": "application/octet-stream"})
    def log_message(self, *args):
        pass
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Content-Security-Policy", "frame-ancestors 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        super().end_headers()
    def send_head(self):
        if self.headers.get("Host", "").lower() not in {
            "localhost:%s" % self.server.server_port, "127.0.0.1:%s" % self.server.server_port}:
            return self.send_error(403)
        try:
            q=unquote(urlsplit(self.path).path)
            if q=="/": q="/index.html"
            src=(ROOT/q[1:]).resolve()
            rel=src.relative_to(ROOT)
            ok=rel.as_posix() in PAGES or (rel.parts[0]=="media" and src.suffix in ASSETS)
            if not ok or not src.is_file() or Path(self.translate_path(self.path if q!="/index.html" else q)).resolve()!=src:
                return self.send_error(404)
            if q=="/index.html": self.path=q
        except (ValueError, IndexError, OSError, RuntimeError):
            return self.send_error(404)
        return super().send_head()

class Local(ThreadingHTTPServer):
    request_queue_size=64
    allow_reuse_address=False

if __name__=="__main__":
    opts=argparse.ArgumentParser(description="ZijinRi local tour")
    opts.add_argument("--port",type=int,default=8916)
    opts.add_argument("--no-open",action="store_true")
    cfg=opts.parse_args()
    handler=partial(Tour,directory=str(ROOT))
    try:
        server=Local(("127.0.0.1",cfg.port),handler)
    except OSError:
        server=Local(("127.0.0.1",0),handler)
    with server:
        url="http://127.0.0.1:%s/"%server.server_port
        print(url,flush=True)
        if not cfg.no_open:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

