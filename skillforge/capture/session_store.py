"""Session storage and management."""
import json
import time
from pathlib import Path
from typing import Dict, List, Any
from skillforge.storage.local import LocalStorage

class SessionStore:
    def __init__(self, storage_path: str):
        self.storage = LocalStorage(base_path=storage_path)
        self.sessions_dir = "sessions"
    
    def start_session(self, session_id: str) -> None:
        session = {
            "session_id": session_id,
            "timestamp": time.time(),
            "messages": [],
            "metadata": {},
        }
        self._save_session_file(session)
    
    def append_message(self, session_id: str, message: Dict[str, Any]) -> None:
        session = self.load_session(session_id)
        session["messages"].append(message)
        self._save_session_file(session)
    
    def save_session(self, session: Dict[str, Any]) -> None:
        self._save_session_file(session)
    
    def load_session(self, session_id: str) -> Dict[str, Any]:
        path = f"{self.sessions_dir}/{session_id}.json"
        return json.loads(self.storage.read(path))
    
    def list_sessions(self) -> List[str]:
        paths = self.storage.list(self.sessions_dir)
        return [Path(p).stem for p in paths if p.endswith('.json')]
    
    def _save_session_file(self, session: Dict[str, Any]) -> None:
        path = f"{self.sessions_dir}/{session['session_id']}.json"
        self.storage.write(path, json.dumps(session, indent=2))
