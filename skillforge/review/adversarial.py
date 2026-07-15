"""Adversarial review checklist and scoring."""
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class AdversarialReviewer:
    """Performs adversarial review of skills with checklist and scoring."""

    CHECKLIST = [
        "edge_cases",           # Handles edge cases
        "error_handling",       # Has error handling
        "security",             # Security considerations
        "performance",          # Performance implications
        "documentation",        # Documentation quality
        "dependencies",         # External dependencies
        "breaking_changes",     # Backward compatibility
        "test_coverage",        # Test coverage
    ]

    def __init__(self):
        self.results: Dict[str, Dict[str, Any]] = {}

    def review(self, skill: Dict[str, Any]) -> Dict[str, Any]:
        """Perform adversarial review on a skill.

        Returns a dict with checklist scores and overall verdict.
        """
        metadata = skill.get("metadata", {}) if isinstance(skill, dict) else {}
        body = skill.get("body", "")

        checklist_scores = {}
        for item in self.CHECKLIST:
            # Score each checklist item based on skill content
            score = self._score_item(item, metadata, body)
            checklist_scores[item] = score

        overall = sum(checklist_scores.values()) / len(checklist_scores) if checklist_scores else 0

        result = {
            "skill_name": metadata.get("name", "unknown"),
            "checklist": checklist_scores,
            "overall_score": round(overall, 2),
            "verdict": "pass" if overall >= 0.7 else "needs_work",
        }

        self.results[metadata.get("name", "unknown")] = result
        logger.info("Adversarial review: %s → %.2f (%s)",
                     metadata.get("name"), overall, result["verdict"])
        return result

    def _score_item(self, item: str, metadata: Dict[str, Any], body: str) -> float:
        """Score a single checklist item based on skill content."""
        body_lower = body.lower()

        if item == "edge_cases":
            return 0.8 if any(w in body_lower for w in ["edge", "null", "empty", "invalid"]) else 0.4
        elif item == "error_handling":
            return 0.8 if any(w in body_lower for w in ["error", "exception", "catch", "try"]) else 0.3
        elif item == "security":
            return 0.7 if any(w in body_lower for w in ["security", "auth", "token", "permission"]) else 0.5
        elif item == "performance":
            return 0.6 if any(w in body_lower for w in ["performance", "fast", "cache", "optimize"]) else 0.5
        elif item == "documentation":
            return min(1.0, len(body) / 500)
        elif item == "dependencies":
            return 0.7 if metadata.get("parameters") else 0.8
        elif item == "breaking_changes":
            return 0.9 if metadata.get("version") and metadata["version"].startswith("1.") else 0.6
        elif item == "test_coverage":
            return 0.7 if any(w in body_lower for w in ["test", "assert", "verify"]) else 0.3
        return 0.5
