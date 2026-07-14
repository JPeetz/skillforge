"""Skill execution/creation from session data."""
from pathlib import Path
from typing import Dict, Any
import yaml

class SkillExecutor:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def execute(self, skill_proposal: Dict[str, Any]) -> Dict[str, Any]:
        name = skill_proposal.get("name")
        if not name:
            return {"status": "error", "message": "Skill must have a name"}
        
        skill_path = self.output_dir / f"{name}.md"
        metadata = {k: skill_proposal.get(k) for k in ["name", "description", "version"]}
        front_matter = yaml.dump(metadata, default_flow_style=False)
        content = f"---\n{front_matter}---\n\n{skill_proposal.get('body', '')}"
        skill_path.write_text(content)
        
        return {"status": "created", "skill_name": name, "path": str(skill_path)}
