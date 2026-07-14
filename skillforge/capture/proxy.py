"""HTTP proxy for intercepting agent API calls."""
from typing import Optional

class ProxyServer:
    def __init__(self, port: int, upstream_url: str, session_store: Optional[object] = None):
        self.port = port
        self.upstream_url = upstream_url
        self.session_store = session_store
        self._is_running = False
    
    def start(self) -> None:
        self._is_running = True
    
    def stop(self) -> None:
        self._is_running = False
    
    def is_running(self) -> bool:
        return self._is_running
