import os
import tempfile
import pytest
from skillforge.config import Config, ConfigError

def test_config_defaults():
    config = Config()
    assert config.storage_type == "local"
    assert config.log_level == "INFO"

def test_config_from_env():
    os.environ["SKILLFORGE_STORAGE_TYPE"] = "s3"
    config = Config()
    assert config.storage_type == "s3"
    del os.environ["SKILLFORGE_STORAGE_TYPE"]

def test_config_invalid_storage_type():
    os.environ["SKILLFORGE_STORAGE_TYPE"] = "invalid"
    with pytest.raises(ConfigError):
        Config()
    del os.environ["SKILLFORGE_STORAGE_TYPE"]
