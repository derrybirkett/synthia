"""State management for topic tracking."""
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional


class TopicState:
    """Track explored topics and their exploration dates."""

    def __init__(self, state_file: Optional[str] = None):
        """Initialize topic state.

        Args:
            state_file: Path to JSON state file. If None, state is not persisted.
        """
        self.state_file = Path(state_file) if state_file else None
        self._explored_topics: dict[str, str] = {}

        if self.state_file and self.state_file.exists():
            self._load()

    def _load(self) -> None:
        """Load state from file."""
        with open(self.state_file) as f:
            data = json.load(f)
            self._explored_topics = data.get("explored_topics", {})

    def save(self) -> None:
        """Save state to file."""
        if not self.state_file:
            return

        self.state_file.parent.mkdir(parents=True, exist_ok=True)

        with open(self.state_file, "w") as f:
            json.dump({"explored_topics": self._explored_topics}, f, indent=2)

    def add_explored_topic(self, topic: str, date: str) -> None:
        """Add a topic with its exploration date.

        Args:
            topic: Topic name
            date: Date in YYYY-MM-DD format
        """
        self._explored_topics[topic] = date

    def get_explored_topics(self) -> dict[str, str]:
        """Get all explored topics with dates.

        Returns:
            Dictionary mapping topic names to exploration dates
        """
        return self._explored_topics.copy()

    def is_recently_explored(self, topic: str, days: int = 90) -> bool:
        """Check if topic was explored within the given timeframe.

        Args:
            topic: Topic name to check
            days: Number of days to consider as "recent"

        Returns:
            True if topic was explored within the timeframe, False otherwise
        """
        if topic not in self._explored_topics:
            return False

        explored_date = datetime.fromisoformat(self._explored_topics[topic])
        cutoff_date = datetime.now() - timedelta(days=days)

        return explored_date > cutoff_date
