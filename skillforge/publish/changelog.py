"""CHANGELOG and DEVLOG management."""
from typing import Dict, List, Any
from datetime import datetime

class ChangelogManager:
    def __init__(self):
        self.entries = []
    
    def add_entry(self, entry: Dict[str, Any]) -> None:
        self.entries.append({
            "version": entry.get("version"),
            "date": entry.get("date", datetime.now().strftime("%Y-%m-%d")),
            "changes": entry.get("changes", []),
        })
    
    def get_changelog(self) -> str:
        if not self.entries:
            return "# CHANGELOG\n\nNo entries yet.\n"
        
        lines = ["# CHANGELOG\n"]
        for entry in sorted(self.entries, key=lambda e: e["date"], reverse=True):
            lines.append(f"\n## [{entry['version']}] - {entry['date']}\n")
            for change in entry.get("changes", []):
                lines.append(f"- {change}\n")
        return "".join(lines)
