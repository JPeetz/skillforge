"""Session summarization into actionable insights."""
from typing import Dict, List, Any

class SessionSummarizer:
    def summarize(self, session: Dict[str, Any]) -> Dict[str, Any]:
        messages = session.get("messages", [])
        return {
            "session_id": session.get("session_id"),
            "key_points": [m.get("content", "")[:100] for m in messages[:5] if len(m.get("content", "")) > 20],
            "skills_referenced": [],
            "message_count": len(messages),
            "quality_score": min(0.5 + len(messages) / 20, 1.0),
        }
