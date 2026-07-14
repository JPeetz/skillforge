"""Session summarizer for the evolution pipeline.

Extracts trajectories from sessions, identifying user intent and assistant approach.
"""

from typing import Any, Dict, List


class SessionSummarizer:
    """Summarizes sessions into skill evolution trajectories."""

    def summarize(self, session: Dict[str, Any]) -> Dict[str, Any]:
        """Create trajectory summary from session.

        Args:
            session: Session dictionary with 'session_id' and 'messages' keys.

        Returns:
            Trajectory dictionary with extracted intent, approach, and metadata.
        """
        messages = session.get("messages", [])

        if not messages:
            return {
                "session_id": session.get("session_id"),
                "turn_count": 0,
                "total_messages": 0,
                "user_intent": "",
                "assistant_approach": "",
            }

        # Extract user and assistant messages
        user_messages = [m for m in messages if m.get("role") == "user"]
        assistant_messages = [m for m in messages if m.get("role") == "assistant"]

        # Build trajectory
        trajectory = {
            "session_id": session.get("session_id"),
            "agent_id": session.get("agent_id", "unknown"),
            "turn_count": len(user_messages),
            "total_messages": len(messages),
            "user_intent": self._extract_intent(user_messages),
            "assistant_approach": self._extract_approach(assistant_messages),
            "user_messages": [m.get("content", "") for m in user_messages],
            "assistant_messages": [m.get("content", "") for m in assistant_messages],
        }

        return trajectory

    def _extract_intent(self, user_messages: List[Dict[str, Any]]) -> str:
        """Extract overall user intent from messages.

        Args:
            user_messages: List of user message dictionaries.

        Returns:
            Combined user intent string (truncated to 200 chars).
        """
        if not user_messages:
            return ""

        # Simple heuristic: combine all user messages
        return " ".join(m.get("content", "") for m in user_messages)[:200]

    def _extract_approach(self, assistant_messages: List[Dict[str, Any]]) -> str:
        """Extract assistant's approach from responses.

        Args:
            assistant_messages: List of assistant message dictionaries.

        Returns:
            Combined assistant approach string (truncated to 200 chars).
        """
        if not assistant_messages:
            return ""

        # Simple heuristic: combine all assistant messages
        return " ".join(m.get("content", "") for m in assistant_messages)[:200]
