"""Configuration management for Synthia."""
import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


class Config:
    """Manage Synthia configuration from YAML and environment variables."""

    def __init__(self, config_path: str = "config.yaml"):
        """Initialize configuration.

        Args:
            config_path: Path to YAML configuration file

        Raises:
            ValueError: If required environment variables are missing
            FileNotFoundError: If config file doesn't exist
        """
        load_dotenv()

        # Validate required environment variables
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        if not self.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required")

        # Load YAML configuration
        config_file = Path(config_path)
        if not config_file.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(config_file) as f:
            self._config = yaml.safe_load(f)

    @property
    def schedule(self) -> dict[str, Any]:
        """Get schedule configuration."""
        return self._config.get("schedule", {})

    @property
    def topics(self) -> dict[str, Any]:
        """Get topics configuration."""
        return self._config.get("topics", {})

    @property
    def research(self) -> dict[str, Any]:
        """Get research configuration."""
        return self._config.get("research", {})

    @property
    def writing(self) -> dict[str, Any]:
        """Get writing configuration."""
        return self._config.get("writing", {})

    @property
    def publishing(self) -> dict[str, Any]:
        """Get publishing configuration."""
        return self._config.get("publishing", {})
