"""Session aggregation by skill."""
from typing import Dict, List, Any

class SessionAggregator:
    def aggregate(self, sessions: List[Dict[str, Any]]) -> Dict[str, List[Dict]]:
        skill_groups = {}
        for session in sessions:
            for skill in session.get("skill_refs", []):
                skill_groups.setdefault(skill, []).append(session)
        return skill_groups
