import tempfile
import json
from skillforge.storage.local import LocalStorage


def test_local_storage_write_read():
    """LocalStorage persists and retrieves data using bucket/key pattern."""
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(base_path=tmpdir)
        data = {"id": "test", "messages": []}
        storage.write("sessions", "test_session", data)
        result = storage.read("sessions", "test_session")
        assert result == data


def test_local_storage_exists():
    """LocalStorage checks object existence."""
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(base_path=tmpdir)
        storage.write("sessions", "exists_session", {"id": "exists"})
        assert storage.exists("sessions", "exists_session")
        assert not storage.exists("sessions", "missing_session")
