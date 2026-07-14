import tempfile
import json
from skillforge.storage.local import LocalStorage

def test_local_storage_write_read():
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(base_path=tmpdir)
        data = {"id": "test"}
        storage.write("test.json", json.dumps(data))
        assert json.loads(storage.read("test.json")) == data

def test_local_storage_exists():
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(base_path=tmpdir)
        storage.write("exists.json", '{}')
        assert storage.exists("exists.json")
        assert not storage.exists("missing.json")
