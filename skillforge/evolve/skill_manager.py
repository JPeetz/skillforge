"""Skill loading, creation, and management."""
import yaml
import logging
from pathlib import Path
from typing import Dict, List, Any, Tuple

logger = logging.getLogger(__name__)


class SkillManager:
    """Manages skills as SKILL.md files with YAML frontmatter."""

    def __init__(self, skills_dir: str):
        self.skills_dir = Path(skills_dir)
        self.skills_dir.mkdir(parents=True, exist_ok=True)

    def create_skill(self, name: str, metadata: Dict[str, Any], body: str) -> str:
        """Create a new skill file. Returns the file path."""
        skill_path = self.skills_dir / f"{name}.md"
        front_matter = yaml.dump(metadata, default_flow_style=False)
        content = f"---\n{front_matter}---\n\n{body}"
        skill_path.write_text(content)
        logger.info("Created skill: %s at %s", name, skill_path)
        return str(skill_path)

    def load_skill(self, name: str) -> Dict[str, Any]:
        """Load a skill file. Returns {"name":..., "metadata":{...}, "body":...}."""
        skill_path = self.skills_dir / f"{name}.md"
        if not skill_path.exists():
            raise FileNotFoundError(f"Skill not found: {name}")

        try:
            content = skill_path.read_text()
        except Exception as e:
            raise FileNotFoundError(f"Could not read skill file: {name}") from e

        metadata, body = self._parse_skill_file(content)
        return {
            "name": name,
            "metadata": metadata,
            "body": body,
        }

    def _parse_skill_file(self, content: str) -> Tuple[Dict[str, Any], str]:
        """Parse YAML frontmatter from skill file content.
        Returns (metadata_dict, body_string)."""
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                try:
                    metadata = yaml.safe_load(parts[1]) or {}
                except yaml.YAMLError as e:
                    logger.warning("Failed to parse YAML frontmatter: %s", e)
                    metadata = {}
                body = parts[2].strip()
                return metadata, body
        return {}, content.strip()

    def update_skill(self, name: str, metadata: Dict[str, Any], body: str) -> None:
        """Update an existing skill with new metadata and body."""
        skill_path = self.skills_dir / f"{name}.md"
        front_matter = yaml.dump(metadata, default_flow_style=False)
        content = f"---\n{front_matter}---\n\n{body}"
        skill_path.write_text(content)
        logger.info("Updated skill: %s", name)

    def list_skills(self) -> List[str]:
        """List all skill names (without .md extension)."""
        return sorted([p.stem for p in self.skills_dir.glob("*.md")])

    def delete_skill(self, name: str) -> None:
        """Delete a skill file."""
        skill_path = self.skills_dir / f"{name}.md"
        if skill_path.exists():
            skill_path.unlink()
            logger.info("Deleted skill: %s", name)
