import tempfile
from skillforge.capture.session_store import SessionStore
from skillforge.capture.proxy import ProxyServer

def test_session_store_save_load(sample_session):
    with tempfile.TemporaryDirectory() as tmpdir:
        store = SessionStore(storage_path=tmpdir)
        store.save_session(sample_session)
        loaded = store.load_session("test_session_1")
        assert loaded["session_id"] == "test_session_1"

def test_proxy_server():
    proxy = ProxyServer(port=8888, upstream_url="https://api.example.com")
    assert proxy.port == 8888
    assert proxy.upstream_url == "https://api.example.com"
