import pytest
from skillforge.evolve.pipeline.summarizer import SessionSummarizer


def test_summarizer_creates_trajectory():
    """Summarizer builds session trajectory from messages."""
    session = {
        "session_id": "sess_123",
        "messages": [
            {"role": "user", "content": "How do I validate email?"},
            {"role": "assistant", "content": "Use regex pattern xyz"},
            {"role": "user", "content": "What about edge cases?"},
            {"role": "assistant", "content": "Handle null, empty, special chars"},
        ],
    }

    summarizer = SessionSummarizer()
    trajectory = summarizer.summarize(session)

    assert trajectory["session_id"] == "sess_123"
    assert trajectory["turn_count"] == 2  # 2 user turns
    assert trajectory["total_messages"] == 4
    assert "user_intent" in trajectory
    assert "assistant_approach" in trajectory


def test_summarizer_extracts_intent():
    """Summarizer identifies user intent from messages."""
    session = {
        "session_id": "sess_456",
        "messages": [
            {"role": "user", "content": "Can you help me write a test for this function?"},
        ],
    }

    summarizer = SessionSummarizer()
    trajectory = summarizer.summarize(session)

    assert "test" in trajectory["user_intent"].lower() or "write" in trajectory["user_intent"].lower()


def test_summarizer_handles_empty_session():
    """Summarizer handles sessions with no messages gracefully."""
    session = {
        "session_id": "sess_empty",
        "messages": [],
    }

    summarizer = SessionSummarizer()
    trajectory = summarizer.summarize(session)

    assert trajectory["turn_count"] == 0
    assert trajectory["total_messages"] == 0
