# tests/test_config.py
import os
import tempfile
from pathlib import Path
import pytest
from skillforge.config import Config

def test_config_load_from_yaml():
    """Config loads from YAML file."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_file = Path(tmpdir) / "skillforge.yaml"
        config_file.write_text("""
storage:
  type: local
  path: /tmp/sessions

capture:
  proxy_port: 8000
  upstream_url: https://api.openai.com

quality_gate:
  mode: validated
  min_prm_score: 0.7
""")
        config = Config.load(str(config_file))
        assert config.storage["type"] == "local"
        assert config.capture["proxy_port"] == 8000
        assert config.quality_gate["min_prm_score"] == 0.7

def test_config_default_values():
    """Config provides sensible defaults."""
    config = Config()
    assert config.storage["type"] == "local"
    assert config.capture["proxy_port"] == 8000
    assert config.quality_gate["mode"] == "reviewed"

def test_config_merge_override():
    """Config merges user settings over defaults."""
    config = Config({"capture": {"proxy_port": 9000}})
    assert config.capture["proxy_port"] == 9000
    assert config.storage["type"] == "local"  # default unchanged
