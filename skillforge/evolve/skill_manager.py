"""Skill loading, creation, and management."""
import yaml
from pathlib import Path
from typing import Dict, List, Any

class SkillManager:
    def __init__(self, skills_dir: str):
        self.skills_dir = Path(skills_dir)
        self.skills_dir.mkdir(parents=True, exist_ok=True)
    
    def create_skill(self, skill: Dict[str, Any]) -> None:
        name = skill["name"]
        skill_path = self.skills_dir / f"{name}.md"
        
        metadata = {
            "name": skill.get("name"),
            "description": skill.get("description", ""),
            "version": skill.get("version", "1.0.0"),
        }
        
        if "category" in skill:
            metadata["category"] = skill["category"]
        if "tags" in skill:
            metadata["tags"] = skill["tags"]
        
        front_matter = yaml.dump(metadata, default_flow_style=False)
        body = skill.get("body", "")
        content = f"---\n{front_matter}---\n\n{body}"
        skill_path.write_text(content)
    
    def load_skill(self, skill_name: str) -> Dict[str, Any]:
        skill_path = self.skills_dir / f"{skill_name}.md"
        if not skill_path.exists():
            raise FileNotFoundError(f"Skill not found: {skill_name}")
        
        content = skill_path.read_text()
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                metadata = yaml.safe_load(parts[1]) or {}
                metadata["body"] = parts[2].strip()
                return metadata
        return {"name": skill_name, "body": content}
    
    def list_skills(self) -> List[str]:
        return sorted([p.stem for p in self.skills_dir.glob("*.md")])
    
    def update_skill(self, skill_name: str, updates: Dict[str, Any]) -> None:
        skill = self.load_skill(skill_name)
        skill.update(updates)
        self.create_skill(skill)
    
    def delete_skill(self, skill_name: str) -> None:
        (self.skills_dir / f"{skill_name}.md").unlink(missing_ok=True)
