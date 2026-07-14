# skillforge/config.py
import os
from pathlib import Path
from typing import Any, Dict, Optional
import yaml

class Config:
    """Unified configuration for SkillForge."""

    DEFAULT_CONFIG = {
        "storage": {
            "type": "local",
            "path": os.path.expanduser("~/.skillforge/storage"),
        },
        "capture": {
            "proxy_port": 8000,
            "upstream_url": "https://api.openai.com",
            "record_enabled": True,
        },
        "evolve": {
            "engine": "workflow",  # or "agent"
            "summarizer_model": "gpt-4",
        },
        "quality_gate": {
            "mode": "reviewed",  # "direct", "validated", "reviewed"
            "min_prm_score": 0.7,
            "min_evaluation_score": 0.6,
        },
        "publish": {
            "github_owner": "JPeetz",
            "github_repo": "skillforge",
            "auto_changelog": True,
        },
    }

    def __init__(self, overrides: Optional[Dict[str, Any]] = None):
        """Initialize config with defaults and overrides."""
        self._config = self._deep_copy(self.DEFAULT_CONFIG)
        if overrides:
            self._merge(overrides)

    @classmethod
    def load(cls, path: str) -> "Config":
        """Load config from YAML file."""
        with open(path, "r") as f:
            user_config = yaml.safe_load(f) or {}
        return cls(user_config)

    def _deep_copy(self, obj: Any) -> Any:
        """Deep copy a nested dict structure."""
        if isinstance(obj, dict):
            return {k: self._deep_copy(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._deep_copy(item) for item in obj]
        else:
            return obj

    def _merge(self, overrides: Dict[str, Any]) -> None:
        """Recursively merge override dict into config."""
        for key, value in overrides.items():
            if isinstance(value, dict) and key in self._config:
                if isinstance(self._config[key], dict):
                    self._config[key].update(value)
                else:
                    self._config[key] = value
            else:
                self._config[key] = value

    def __getattr__(self, name: str) -> Any:
        """Access config sections as attributes."""
        if name.startswith("_"):
            return object.__getattribute__(self, name)
        if name in self._config:
            return self._config[name]
        raise AttributeError(f"Config has no section '{name}'")

    def get(self, section: str, key: str, default: Any = None) -> Any:
        """Get nested config value with default."""
        return self._config.get(section, {}).get(key, default)

    def save(self, path: str) -> None:
        """Save config to YAML file."""
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            yaml.dump(self._config, f, default_flow_style=False)
