# tests/capture/test_session_store.py
import json
import tempfile
from datetime import datetime
from pathlib import Path
import pytest
from skillforge.capture.session_store import SessionStore
from skillforge.storage.local import LocalStorage


@pytest.fixture
def session_store():
    """Create temporary session store."""
    with tempfile.TemporaryDirectory() as tmpdir:
        storage = LocalStorage(tmpdir)
        yield SessionStore(storage)


def test_session_store_create_session(session_store):
    """SessionStore creates and returns session objects."""
    session = session_store.create_session("agent_001")

    assert session["agent_id"] == "agent_001"
    assert "session_id" in session
    assert "created_at" in session
    assert session["messages"] == []


def test_session_store_add_message(session_store):
    """SessionStore appends messages to session."""
    session = session_store.create_session("agent_001")
    session_id = session["session_id"]

    session_store.add_message(session_id, "user", "Hello, what skills do you have?")
    session_store.add_message(session_id, "assistant", "I have 5 skills...")

    retrieved = session_store.get_session(session_id)
    assert len(retrieved["messages"]) == 2
    assert retrieved["messages"][0]["role"] == "user"
    assert retrieved["messages"][1]["role"] == "assistant"


def test_session_store_persist_and_retrieve(session_store):
    """SessionStore persists sessions to storage."""
    session = session_store.create_session("agent_001")
    session_id = session["session_id"]

    session_store.add_message(session_id, "user", "test message")
    session_store.save_session(session_id)

    # Retrieve from persistent storage
    retrieved = session_store.get_session(session_id)
    assert retrieved["session_id"] == session_id
    assert len(retrieved["messages"]) == 1


def test_session_store_list_sessions(session_store):
    """SessionStore lists all sessions."""
    session1 = session_store.create_session("agent_001")
    session2 = session_store.create_session("agent_002")

    session_store.save_session(session1["session_id"])
    session_store.save_session(session2["session_id"])

    sessions = session_store.list_sessions()
    assert len(sessions) >= 2
    assert session1["session_id"] in sessions
    assert session2["session_id"] in sessions


def test_session_store_add_message_invalid_session(session_store):
    """SessionStore raises error when adding message to non-existent session."""
    with pytest.raises(ValueError, match="Session .* not found"):
        session_store.add_message("invalid_session_id", "user", "test")


def test_session_store_get_nonexistent_session(session_store):
    """SessionStore raises error when retrieving non-existent session."""
    with pytest.raises(ValueError, match="Session .* not found"):
        session_store.get_session("nonexistent_id")
