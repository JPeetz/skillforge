"""Session storage and management."""
import uuid
import time
import json
import logging
from typing import Dict, List, Any, Optional
from skillforge.storage.base import StorageBackend

logger = logging.getLogger(__name__)


class SessionStore:
    """Manages sessions backed by a StorageBackend using bucket/key pattern."""

    def __init__(self, storage: StorageBackend):
        """Initialize with a StorageBackend, not a path string."""
        self.storage = storage
        self._bucket = "sessions"
        self._cache: Dict[str, Dict[str, Any]] = {}

    def create_session(self, agent_id: str) -> Dict[str, Any]:
        """Create a new session, auto-generating a UUID session_id."""
        session_id = str(uuid.uuid4())
        session = {
            "session_id": session_id,
            "agent_id": agent_id,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "messages": [],
        }
        self._cache[session_id] = session
        self.storage.write(self._bucket, session_id, session)
        logger.info("Created session %s for agent %s", session_id, agent_id)
        return session

    def add_message(self, session_id: str, role: str, content: str) -> None:
        """Append a message to the session identified by session_id."""
        session = self.get_session(session_id)
        message = {
            "role": role,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        session["messages"].append(message)
        self._cache[session_id] = session
        self.storage.write(self._bucket, session_id, session)

    def get_session(self, session_id: str) -> Dict[str, Any]:
        """Retrieve a session by ID. Raises ValueError if not found."""
        if session_id in self._cache:
            return self._cache[session_id]
        try:
            session = self.storage.read(self._bucket, session_id)
            self._cache[session_id] = session
            return session
        except (FileNotFoundError, KeyError):
            raise ValueError(f"Session {session_id} not found")

    def save_session(self, session_id: str) -> None:
        """Persist a session to storage by its session_id."""
        session = self._cache.get(session_id)
        if session is None:
            raise ValueError(f"Session {session_id} not found")
        self.storage.write(self._bucket, session_id, session)
        logger.debug("Saved session %s", session_id)

    def list_sessions(self) -> List[str]:
        """List all stored session IDs."""
        return self.storage.list(self._bucket)
