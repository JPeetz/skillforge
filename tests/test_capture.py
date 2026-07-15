import tempfile
from skillforge.storage.local import LocalStorage
from skillforge.capture.session_store import SessionStore
from skillforge.capture.proxy import ProxyServer


def test_session_store_save_load(sample_session):
    """SessionStore persists and retrieves sessions."""
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(tmpdir)
        store = SessionStore(storage)

        # Save the sample session manually
        storage.write("sessions", sample_session["session_id"], sample_session)

        # Load it back using the correct session_id
        loaded = store.get_session(sample_session["session_id"])
        assert loaded["session_id"] == sample_session["session_id"]
        assert loaded["agent_id"] == "agent_test"


def test_proxy_server():
    """ProxyServer initializes with correct attributes."""
    proxy = ProxyServer(port=8888, upstream_url="https://api.example.com")
    assert proxy.port == 8888
    assert proxy.upstream_url == "https://api.example.com"
