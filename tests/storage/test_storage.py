# tests/storage/test_storage.py
import json
import os
import tempfile
from pathlib import Path
import pytest
from skillforge.storage.local import LocalStorage

@pytest.fixture
def temp_storage_dir():
    """Create temporary storage directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir

def test_local_storage_write_and_read(temp_storage_dir):
    """LocalStorage persists and retrieves data."""
    storage = LocalStorage(temp_storage_dir)

    data = {"session_id": "sess_123", "messages": [{"role": "user", "content": "test"}]}
    storage.write("sessions", "sess_123", data)

    result = storage.read("sessions", "sess_123")
    assert result == data

def test_local_storage_list_objects(temp_storage_dir):
    """LocalStorage lists objects in a bucket."""
    storage = LocalStorage(temp_storage_dir)

    storage.write("sessions", "sess_001", {"id": "sess_001"})
    storage.write("sessions", "sess_002", {"id": "sess_002"})

    keys = storage.list("sessions")
    assert set(keys) == {"sess_001", "sess_002"}

def test_local_storage_exists(temp_storage_dir):
    """LocalStorage checks object existence."""
    storage = LocalStorage(temp_storage_dir)

    storage.write("sessions", "sess_123", {"id": "sess_123"})

    assert storage.exists("sessions", "sess_123")
    assert not storage.exists("sessions", "nonexistent")

def test_local_storage_delete(temp_storage_dir):
    """LocalStorage deletes objects."""
    storage = LocalStorage(temp_storage_dir)

    storage.write("sessions", "sess_123", {"id": "sess_123"})
    storage.delete("sessions", "sess_123")

    assert not storage.exists("sessions", "sess_123")
