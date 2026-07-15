"""SEO/GEO metadata generation for skills."""
import logging
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class SEOGEOMetadata:
    """Generates SEO and GEO (Generative Engine Optimization) metadata for skills."""

    def generate(self, skill: Dict[str, Any]) -> Dict[str, Any]:
        """Generate SEO/GEO metadata for a skill.

        Returns a dict with meta_title, meta_description, keywords, and geo_tags.
        """
        metadata = skill.get("metadata", {}) if isinstance(skill, dict) else {}
        body = skill.get("body", "")

        name = metadata.get("name", "skill")
        description = metadata.get("description", "")

        # Extract keywords from body
        keywords = self._extract_keywords(body)

        # Generate meta fields
        meta_title = f"{name.replace('_', ' ').replace('-', ' ').title()} — AI Skill"
        meta_description = description[:160] if description else f"An AI skill for {name}"

        return {
            "meta_title": meta_title,
            "meta_description": meta_description,
            "keywords": keywords,
            "geo_tags": {
                "entity_type": metadata.get("type", "utility"),
                "capability": name,
                "use_case": description[:100] if description else name,
            },
        }

    def _extract_keywords(self, body: str) -> List[str]:
        """Extract meaningful keywords from skill body."""
        # Simple keyword extraction based on capitalized words and domain terms
        import re

        # Find words that look like technical terms
        words = re.findall(r'\b[A-Za-z][a-z]+(?:\.[A-Za-z]+)?\b', body)

        # Filter short words and duplicates
        stop_words = {"the", "and", "for", "this", "that", "with", "from", "your", "use"}
        keywords = []
        seen = set()
        for word in words:
            low = word.lower()
            if len(word) > 3 and low not in stop_words and low not in seen:
                seen.add(low)
                keywords.append(low)
                if len(keywords) >= 10:
                    break

        return keywords
