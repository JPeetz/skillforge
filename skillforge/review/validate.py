"""Structural validation for skills."""
import re
from typing import List, Dict, Any

class ValidationError(Exception):
    pass

class SkillValidator:
    def validate(self, skill: Dict[str, Any]) -> List[str]:
        errors = []
        
        if "name" not in skill:
            errors.append("Skill must have a 'name' field")
        elif not re.match(r'^[a-z0-9\-]+$', skill["name"]):
            errors.append("Skill 'name' must contain only lowercase letters, digits, and hyphens")
        
        if "description" not in skill or not skill["description"]:
            errors.append("Skill must have a 'description' field")
        
        if "version" not in skill or not self._is_valid_semver(skill["version"]):
            errors.append("Skill 'version' must be valid semver")
        
        if "body" not in skill or not skill["body"]:
            errors.append("Skill must have a 'body' field")
        
        return errors
    
    def _is_valid_semver(self, version: str) -> bool:
        return bool(re.match(r'^\d+\.\d+\.\d+', version))
