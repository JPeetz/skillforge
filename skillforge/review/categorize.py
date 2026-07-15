"""Skill taxonomy and categorization."""
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)

KNOWN_CATEGORIES = {
    "utility": "General-purpose utility skills",
    "analysis": "Data analysis and processing skills",
    "integration": "API and service integration skills",
    "workflow": "Multi-step workflow orchestration skills",
    "custom": "Custom-defined skills",
    "security": "Security and auditing skills",
    "testing": "Testing and quality assurance skills",
    "documentation": "Documentation generation skills",
    "devops": "DevOps and infrastructure skills",
}


class SkillCategorizer:
    """Categorizes skills based on metadata and content analysis."""

    def categorize(self, skill: Dict[str, Any]) -> str:
        """Determine the category for a skill.

        Returns the category name (e.g., 'utility', 'analysis').
        """
        metadata = skill.get("metadata", {}) if isinstance(skill, dict) else {}
        body = skill.get("body", "")

        # Use explicit type if present
        if "type" in metadata and metadata["type"] in KNOWN_CATEGORIES:
            return metadata["type"]

        # Infer from content
        body_lower = body.lower()

        if any(w in body_lower for w in ["api", "http", "endpoint", "rest"]):
            return "integration"
        elif any(w in body_lower for w in ["test", "assert", "verify", "mock"]):
            return "testing"
        elif any(w in body_lower for w in ["deploy", "docker", "kubernetes", "ci"]):
            return "devops"
        elif any(w in body_lower for w in ["analyze", "data", "statistics", "report"]):
            return "analysis"
        elif any(w in body_lower for w in ["step", "pipeline", "workflow", "orchestrate"]):
            return "workflow"
        elif any(w in body_lower for w in ["security", "audit", "vulnerability"]):
            return "security"
        elif any(w in body_lower for w in ["document", "readme", "generate"]):
            return "documentation"

        return "utility"

    def get_category_description(self, category: str) -> str:
        """Get the description for a category."""
        return KNOWN_CATEGORIES.get(category, "Unknown category")

    def list_categories(self) -> List[str]:
        """List all known categories."""
        return sorted(KNOWN_CATEGORIES.keys())
