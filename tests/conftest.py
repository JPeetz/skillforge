# tests/conftest.py
import tempfile
from pathlib import Path
import pytest
from skillforge.storage.local import LocalStorage
from skillforge.capture.session_store import SessionStore
from skillforge.evolve.skill_manager import SkillManager


@pytest.fixture
def temp_dir():
    """Temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def tmp_skillforge_dir():
    """Create temporary skillforge directory structure."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        (root / "sessions").mkdir(exist_ok=True)
        (root / "skills").mkdir(exist_ok=True)
        (root / "reviews").mkdir(exist_ok=True)
        yield str(root)


@pytest.fixture
def storage(temp_dir):
    """LocalStorage instance for tests (new bucket/key API)."""
    return LocalStorage(temp_dir)


@pytest.fixture
def session_store(temp_dir):
    """SessionStore instance for tests (accepts StorageBackend)."""
    return SessionStore(LocalStorage(temp_dir))


@pytest.fixture
def skill_manager(temp_dir):
    """SkillManager instance for tests."""
    return SkillManager(skills_dir=temp_dir)


@pytest.fixture
def sample_session():
    """Sample session for testing (flat dict for session storage)."""
    return {
        "session_id": "sess_test_001",
        "agent_id": "agent_test",
        "created_at": "2026-07-15T10:00:00",
        "messages": [
            {"role": "user", "content": "How do I validate strings?", "timestamp": "2026-07-15T10:00:01"},
            {"role": "assistant", "content": "Use regex or built-in validators", "timestamp": "2026-07-15T10:00:02"},
        ],
    }


@pytest.fixture
def sample_skill():
    """Sample skill for testing (nested metadata format)."""
    return {
        "metadata": {
            "name": "text-summarizer",
            "description": "Summarizes long text into key points",
            "version": "1.0.0",
        },
        "body": "# Text Summarizer\n\nCondenses text into a concise summary.",
    }
