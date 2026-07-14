"""SkillValidator for checking SKILL.md format compliance."""

import re
from typing import Any, Dict, List


class SkillValidator:
    """Validates SKILL.md structure and metadata."""

    REQUIRED_FIELDS = {"name", "description", "type"}
    VALID_TYPES = {"utility", "analysis", "integration", "workflow", "custom"}

    def validate(self, skill: Dict[str, Any]) -> List[str]:
        """Validate skill structure. Returns list of error messages.

        Args:
            skill: Dictionary with 'metadata' and 'body' keys.

        Returns:
            List of error message strings. Empty list if validation passes.
        """
        errors = []

        metadata = skill.get("metadata", {})
        body = skill.get("body", "")

        # Check required fields
        for field in self.REQUIRED_FIELDS:
            if field not in metadata:
                errors.append(f"Missing required field: '{field}'")

        # Check name format (snake_case)
        if "name" in metadata:
            name = metadata["name"]
            if not re.match(r"^[a-z0-9_]+$", name):
                errors.append(f"Skill name must be snake_case: '{name}'")

        # Check type is valid
        if "type" in metadata:
            skill_type = metadata["type"]
            if skill_type not in self.VALID_TYPES:
                errors.append(
                    f"Invalid type '{skill_type}'. Must be one of: {self.VALID_TYPES}"
                )

        # Check body not empty
        if not body.strip():
            errors.append("Skill body cannot be empty")

        # Check description not empty
        if not metadata.get("description", "").strip():
            errors.append("Skill description cannot be empty")

        return errors
