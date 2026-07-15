"""Unified configuration system for SkillForge."""
import os
import yaml
from pathlib import Path
from typing import Optional, Dict, Any

class ConfigError(Exception):
    pass

class Config:
    def __init__(self, config_file: Optional[str] = None, **kwargs):
        defaults = {
            "storage_type": "local",
            "storage_path": str(Path.home() / ".skillforge" / "storage"),
            "log_level": "INFO",
            "proxy_port": 8000,
            "proxy_upstream_url": "https://api.openrouter.com",
        }
        
        config_dict = defaults.copy()
        
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r') as f:
                file_config = yaml.safe_load(f) or {}
                config_dict.update(file_config)
        
        for key in defaults.keys():
            env_key = f"SKILLFORGE_{key.upper()}"
            if env_key in os.environ:
                config_dict[key] = os.environ[env_key]
        
        config_dict.update(kwargs)
        
        if config_dict["storage_type"] not in ("local", "s3", "oss"):
            raise ConfigError(f"invalid storage type: {config_dict['storage_type']}")
        
        for key, value in config_dict.items():
            setattr(self, key, value)
    
    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in [
            "storage_type", "storage_path", "log_level",
            "proxy_port", "proxy_upstream_url",
        ]}
