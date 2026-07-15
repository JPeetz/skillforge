"""Structural validation for skills."""
import re
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Raised when a skill fails validation."""
    pass


class SkillValidator:
    """Validates skill structure and content.

    Skills are expected in the format:
    {"metadata": {"name":..., "description":..., ...}, "body": "..."}
    """

    def validate(self, skill: Dict[str, Any]) -> List[str]:
        """Validate a skill dict. Returns list of error messages."""
        errors = []
        metadata = skill.get("metadata", {}) if isinstance(skill, dict) else {}

        # Name validation
        if "name" not in metadata:
            errors.append("Skill must have a 'name' field")
        elif not re.match(r'^[a-z0-9_\-]+$', str(metadata["name"])):
            errors.append("Skill 'name' must contain only lowercase letters, digits, and hyphens")

        # Description validation
        if "description" not in metadata or not metadata["description"]:
            errors.append("Skill must have a 'description' field")

        # Version is optional
        if "version" in metadata and not self._is_valid_semver(str(metadata["version"])):
            errors.append("Skill 'version' must be valid semver")

        # Body validation
        if "body" not in skill or not skill.get("body"):
            errors.append("Skill must have a 'body' field")

        return errors

    def _is_valid_semver(self, version: str) -> bool:
        """Check if version string is valid semver."""
        return bool(re.match(r'^\d+\.\d+\.\d+', version))
