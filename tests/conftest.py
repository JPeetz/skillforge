"""Shared test fixtures."""
import tempfile
import pytest
from pathlib import Path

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
def sample_session():
    """Create a sample session."""
    return {
        "session_id": "test_session_1",
        "timestamp": 1626378000,
        "messages": [
            {"role": "user", "content": "How do I summarize text?"},
            {"role": "assistant", "content": "Use a summarization algorithm."},
        ],
    }

@pytest.fixture
def sample_skill():
    """Create a sample skill."""
    return {
        "name": "text-summarizer",
        "description": "Summarizes long text into key points",
        "version": "1.0.0",
        "body": "# Text Summarizer\n\nCondenses text into a concise summary.",
    }
