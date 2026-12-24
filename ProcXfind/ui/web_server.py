"""Loopback-only HTTP server for the browser dashboard."""

import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from typing import Callable
from urllib.parse import urlsplit


WEB_ROOT = Path(__file__).resolve().parent.parent / "web"


class _DashboardHandler(SimpleHTTPRequestHandler):
    server_version = "ProcXFind"
    sys_version = ""

    def __init__(self, *args, snapshot_provider: Callable[[], dict], **kwargs):
        self.snapshot_provider = snapshot_provider
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def do_GET(self) -> None:
        expected_host = f"127.0.0.1:{self.server.server_port}"
        if self.headers.get("Host", "").lower() not in {
            expected_host,
            f"localhost:{self.server.server_port}",
        }:
            self.send_error(403, "This dashboard is available only on this device.")
            return

        path = urlsplit(self.path).path
        if path == "/api/health":
            self._send_json({"ok": True, "scope": "loopback"})
            return
        if path == "/api/snapshot":
            self._send_json(self.snapshot_provider())
            return
        if path == "/":
            self.path = "/index.html"
        super().do_GET()

    def _send_json(self, payload: dict) -> None:
        body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
            "connect-src 'self'; base-uri 'none'; form-action 'self'; "
            "frame-ancestors 'none'; object-src 'none'",
        )
        super().end_headers()

    def log_message(self, format: str, *args) -> None:
        return


class LocalDashboardServer:
    """Serve the dashboard on an ephemeral loopback port."""

    def __init__(self, snapshot_provider: Callable[[], dict]):
        self._snapshot_provider = snapshot_provider
        self._server: ThreadingHTTPServer | None = None
        self._thread: Thread | None = None

    @property
    def url(self) -> str:
        if self._server is None:
            raise RuntimeError("The local dashboard server has not been started.")
        return f"http://127.0.0.1:{self._server.server_port}/"

    def start(self) -> str:
        if self._server is not None:
            return self.url
        if not (WEB_ROOT / "index.html").is_file():
            raise FileNotFoundError(f"Browser dashboard not found: {WEB_ROOT / 'index.html'}")

        handler = partial(_DashboardHandler, snapshot_provider=self._snapshot_provider)
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        server.daemon_threads = True
        self._server = server
        self._thread = Thread(
            target=server.serve_forever,
            name="ProcXFind-Web",
            daemon=True,
        )
        self._thread.start()
        return self.url

    def stop(self) -> None:
        if self._server is None:
            return
        server = self._server
        thread = self._thread
        self._server = None
        self._thread = None
        server.shutdown()
        server.server_close()
        if thread is not None:
            thread.join(timeout=2)
            if thread.is_alive():
                raise RuntimeError("The local dashboard server did not stop in time.")
