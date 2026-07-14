"""SkillManager for loading, parsing, and managing SKILL.md files."""

from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import yaml


class SkillManager:
    """Loads, parses, and manages SKILL.md files."""

    def __init__(self, skill_directory: str):
        """Initialize with skill directory path.

        Args:
            skill_directory: Path to directory containing SKILL.md files.
        """
        self.skill_dir = Path(skill_directory)
        self.skill_dir.mkdir(parents=True, exist_ok=True)

    def load_skill(self, skill_name: str) -> Dict[str, Any]:
        """Load a skill from SKILL.md file.

        Args:
            skill_name: Name of the skill (without .md extension).

        Returns:
            Dictionary with name, metadata, body, and file path.

        Raises:
            FileNotFoundError: If skill file does not exist.
        """
        skill_file = self.skill_dir / f"{skill_name}.md"
        if not skill_file.exists():
            raise FileNotFoundError(f"Skill file not found: {skill_file}")

        content = skill_file.read_text(encoding="utf-8")
        metadata, body = self._parse_skill_file(content)

        return {
            "name": skill_name,
            "metadata": metadata,
            "body": body,
            "file": str(skill_file),
        }

    def list_skills(self) -> List[str]:
        """List all available skills.

        Returns:
            List of skill names (without .md extension).
        """
        return sorted([f.stem for f in self.skill_dir.glob("*.md")])

    def _parse_skill_file(self, content: str) -> Tuple[Dict[str, Any], str]:
        """Parse SKILL.md frontmatter and body.

        Expects format:
        ---
        key: value
        ---

        # Body content

        Args:
            content: File content string.

        Returns:
            Tuple of (metadata dict, body string).
        """
        if not content.startswith("---"):
            return {}, content

        # Find closing ---
        lines = content.split("\n")
        closing_idx = None
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                closing_idx = i
                break

        if closing_idx is None:
            return {}, content

        # Parse frontmatter
        frontmatter_str = "\n".join(lines[1:closing_idx])
        metadata = yaml.safe_load(frontmatter_str) or {}

        # Extract body
        body = "\n".join(lines[closing_idx + 1 :]).strip()

        return metadata, body

    def create_skill(self, name: str, metadata: Dict[str, Any], body: str) -> str:
        """Create new SKILL.md file.

        Args:
            name: Name of the skill.
            metadata: Dictionary of frontmatter metadata.
            body: Markdown body content.

        Returns:
            Path to created skill file.
        """
        skill_file = self.skill_dir / f"{name}.md"

        # Build frontmatter
        frontmatter = yaml.dump(metadata, default_flow_style=False, sort_keys=False)
        content = f"---\n{frontmatter}---\n\n{body}"

        skill_file.write_text(content, encoding="utf-8")
        return str(skill_file)

    def update_skill(self, name: str, metadata: Dict[str, Any], body: str) -> str:
        """Update existing SKILL.md file.

        Args:
            name: Name of the skill.
            metadata: Dictionary of updated frontmatter metadata.
            body: Updated markdown body content.

        Returns:
            Path to updated skill file.
        """
        return self.create_skill(name, metadata, body)
