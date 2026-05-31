"""Test configuration management."""
import os
from pathlib import Path
import pytest


def test_load_config_from_yaml(tmp_path):
    """Test loading configuration from YAML file."""
    from synthia.config import Config

    config_file = tmp_path / "config.yaml"
    config_file.write_text("""
schedule:
  day_of_week: "monday"
  time: "09:00"
topics:
  focus_areas:
    - "test area"
""")

    config = Config(config_path=str(config_file))
    assert config.schedule["day_of_week"] == "monday"
    assert config.topics["focus_areas"] == ["test area"]


def test_config_requires_anthropic_api_key():
    """Test that config validates required API key."""
    from synthia.config import Config

    os.environ.pop("ANTHROPIC_API_KEY", None)

    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        Config()
