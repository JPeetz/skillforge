"""README generation for skills."""
from typing import Dict, Any
from datetime import datetime

class ReadmeGenerator:
    def _get(self, skill: Dict[str, Any], key: str, default: Any = "") -> Any:
        """Get a field from skill, checking both nested metadata and flat formats."""
        if key in skill:
            return skill[key]
        metadata = skill.get("metadata", {})
        if isinstance(metadata, dict) and key in metadata:
            return metadata[key]
        return default

    def generate(self, skill: Dict[str, Any]) -> str:
        return f"""# {self._get(skill, "name", "Unknown")}

> **Version:** {self._get(skill, "version", "1.0.0")}

{self._get(skill, "description", "")}

## Overview

{self._get(skill, "body", "")}

---

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
"""
