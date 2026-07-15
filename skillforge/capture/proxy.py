"""HTTP proxy for intercepting agent API calls."""
import json
import threading
import logging
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.request import Request, urlopen
from urllib.error import URLError
from typing import Optional

logger = logging.getLogger(__name__)


class _ProxyHandler(BaseHTTPRequestHandler):
    """HTTP request handler that forwards to upstream and captures sessions."""

    proxy_server = None  # Set by ProxyServer.start()

    def do_GET(self):
        self._forward("GET")

    def do_POST(self):
        self._forward("POST")

    def do_PUT(self):
        self._forward("PUT")

    def do_DELETE(self):
        self._forward("DELETE")

    def do_PATCH(self):
        self._forward("PATCH")

    def _forward(self, method: str) -> None:
        upstream_url = self.proxy_server.upstream_url + self.path
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length > 0 else None

        try:
            req = Request(upstream_url, data=body, method=method)
            for header, value in self.headers.items():
                if header.lower() not in ("host", "connection"):
                    req.add_header(header, value)

            with urlopen(req, timeout=30) as resp:
                response_body = resp.read()
                self.send_response(resp.status)
                for header, value in resp.getheaders():
                    if header.lower() != "transfer-encoding":
                        self.send_header(header, value)
                self.end_headers()
                self.wfile.write(response_body)

                # Capture session if session_store is available
                if self.proxy_server.session_store:
                    self._capture(method, self.path, body, resp.status, response_body)

        except URLError as e:
            logger.error("Upstream error: %s", e)
            self.send_response(502)
            self.end_headers()
            self.wfile.write(b"Bad Gateway")

    def _capture(self, method: str, path: str, req_body: bytes,
                 status: int, resp_body: bytes) -> None:
        """Record the request/response as a session message."""
        store = self.proxy_server.session_store
        try:
            session_id = getattr(self.proxy_server, "_capture_session_id", None)
            if not session_id:
                session = store.create_session("proxy_capture")
                self.proxy_server._capture_session_id = session["session_id"]
                session_id = session["session_id"]

            content = f"{method} {path} → {status}"
            store.add_message(session_id, "user", content)
        except Exception as e:
            logger.debug("Failed to capture message: %s", e)

    def log_message(self, format, *args):
        """Suppress default HTTP server logging, use our logger."""
        logger.debug("%s - %s", self.client_address[0], format % args)


class ProxyServer:
    """HTTP proxy server that forwards requests and captures sessions."""

    def __init__(self, port: int, upstream_url: str,
                 session_store: Optional[object] = None):
        self.port = port
        self.upstream_url = upstream_url.rstrip("/")
        self.session_store = session_store
        self._server: Optional[HTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._is_running = False
        self._capture_session_id = None

    def start(self) -> None:
        """Start the proxy server in a background thread."""
        if self._is_running:
            logger.warning("Proxy already running")
            return

        handler = type("Handler", (_ProxyHandler,), {"proxy_server": self})
        self._server = HTTPServer(("127.0.0.1", self.port), handler)
        self._thread = threading.Thread(
            target=self._server.serve_forever, daemon=True
        )
        self._thread.start()
        self._is_running = True
        logger.info("Proxy started on port %d → %s", self.port, self.upstream_url)

    def stop(self) -> None:
        """Stop the proxy server gracefully."""
        if self._server:
            self._server.shutdown()
            self._server = None
        self._is_running = False
        logger.info("Proxy stopped")

    def is_running(self) -> bool:
        """Check if the proxy server is currently running."""
        return self._is_running
