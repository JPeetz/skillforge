# skillforge/capture/session_store.py
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from skillforge.storage.base import StorageBackend


class SessionStore:
    """Manages agent session recording and retrieval."""

    def __init__(self, storage: StorageBackend):
        """Initialize with storage backend."""
        self.storage = storage
        self._sessions: Dict[str, Dict[str, Any]] = {}

    def create_session(self, agent_id: str) -> Dict[str, Any]:
        """Create new session for agent."""
        session_id = f"sess_{uuid.uuid4().hex[:12]}"
        session = {
            "session_id": session_id,
            "agent_id": agent_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "messages": [],
        }
        self._sessions[session_id] = session
        return session

    def add_message(self, session_id: str, role: str, content: str) -> None:
        """Add message to session."""
        if session_id not in self._sessions:
            raise ValueError(f"Session {session_id} not found")

        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._sessions[session_id]["messages"].append(message)

    def save_session(self, session_id: str) -> None:
        """Persist session to storage."""
        if session_id not in self._sessions:
            raise ValueError(f"Session {session_id} not found")

        session = self._sessions[session_id]
        self.storage.write("sessions", session_id, session)

    def get_session(self, session_id: str) -> Dict[str, Any]:
        """Retrieve session (from memory or storage)."""
        if session_id in self._sessions:
            return self._sessions[session_id]

        if self.storage.exists("sessions", session_id):
            session = self.storage.read("sessions", session_id)
            self._sessions[session_id] = session
            return session

        raise ValueError(f"Session {session_id} not found")

    def list_sessions(self) -> List[str]:
        """List all session IDs."""
        return self.storage.list("sessions")
