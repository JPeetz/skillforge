"""Session summarization into actionable insights."""
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class SessionSummarizer:
    """Summarizes a session into a trajectory with intent and approach."""

    def summarize(self, session: Dict[str, Any]) -> Dict[str, Any]:
        """Create a trajectory summary from a session.

        Returns dict with keys: session_id, turn_count, total_messages,
        user_intent, assistant_approach.
        """
        messages = session.get("messages", [])
        user_messages = [m for m in messages if m.get("role") == "user"]
        assistant_messages = [m for m in messages if m.get("role") == "assistant"]

        user_intent = (
            user_messages[0].get("content", "")[:200] if user_messages else ""
        )
        assistant_approach = (
            assistant_messages[0].get("content", "")[:200] if assistant_messages else ""
        )

        return {
            "session_id": session.get("session_id", ""),
            "turn_count": len(user_messages),
            "total_messages": len(messages),
            "user_intent": user_intent,
            "assistant_approach": assistant_approach,
        }
