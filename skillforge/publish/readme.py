"""README generation for skills."""
from typing import Dict, Any
from datetime import datetime

class ReadmeGenerator:
    def generate(self, skill: Dict[str, Any]) -> str:
        return f"""# {skill.get("name", "Unknown")}

> **Version:** {skill.get("version", "1.0.0")}

{skill.get("description", "")}

## Overview

{skill.get("body", "")}

---

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
"""
