"""10-dimension skill evaluation."""
from typing import Dict, Any

class SkillEvaluator:
    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or {
            "demand": 0.15, "pain": 0.15, "quality_gap": 0.10,
            "portability": 0.10, "reusability": 0.10, "completeness": 0.10,
            "clarity": 0.10, "accuracy": 0.10, "maintainability": 0.05,
            "adoption": 0.05,
        }
    
    def evaluate(self, skill: Dict[str, Any]) -> Dict[str, float]:
        scores = {
            "demand": min(1.0, len(skill.get("description", "")) / 100),
            "pain": 0.6,
            "quality_gap": 0.65,
            "portability": 0.5,
            "reusability": 0.8 if "example" in skill.get("body", "").lower() else 0.5,
            "completeness": 0.6,
            "clarity": min(1.0, (len(skill.get("description", "")) + len(skill.get("body", ""))) / 500),
            "accuracy": 0.9 if skill.get("version") else 0.6,
            "maintainability": 0.75,
            "adoption": 0.7,
        }
        scores["overall"] = sum(scores.get(d, 0) * self.weights.get(d, 0) for d in self.weights)
        return scores
