"""Adapter for SkillClaw session format."""
import logging
from typing import Dict, Any, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class ClawAdapter:
    """Converts SkillClaw session format to SkillForge session format."""

    def adapt(self, claw_session: Dict[str, Any]) -> Dict[str, Any]:
        """Convert a SkillClaw session to SkillForge session format."""
        messages = []
        for turn in claw_session.get("turns", []):
            messages.append({
                "role": turn.get("role", "user"),
                "content": turn.get("text", ""),
                "timestamp": turn.get("timestamp", ""),
            })

        return {
            "session_id": claw_session.get("id", ""),
            "agent_id": claw_session.get("agent", ""),
            "created_at": claw_session.get("started_at", ""),
            "messages": messages,
        }

    def load_from_file(self, path: str) -> Dict[str, Any]:
        """Load a SkillClaw session file and adapt it."""
        import json
        with open(path, "r") as f:
            claw_data = json.load(f)
        return self.adapt(claw_data)
