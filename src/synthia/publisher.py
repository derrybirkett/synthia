"""Publishing system for outputting content."""
from datetime import datetime
from pathlib import Path
from typing import Any


class Publisher:
    """Publish content to markdown files."""

    def __init__(self, output_dir: str = "output"):
        """Initialize publisher.

        Args:
            output_dir: Directory for output files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _format_markdown(self, content: dict[str, str], topic: str, date: str) -> str:
        """Format content with frontmatter.

        Args:
            content: Content with title and body
            topic: Original topic
            date: Publication date

        Returns:
            Formatted markdown with frontmatter
        """
        frontmatter = f"""---
title: "{content['title']}"
date: {date}
topic: "{topic}"
author: Synthia
---

"""
        return frontmatter + content["content"]

    def publish(self, content: dict[str, str], topic: str, date: str) -> str:
        """Publish content to markdown file.

        Args:
            content: Content with title and body
            topic: Original topic
            date: Publication date in YYYY-MM-DD format

        Returns:
            Path to published file
        """
        # Create filename from date and topic
        topic_slug = topic.lower().replace(" ", "-").replace(":", "")
        filename = f"{date}-{topic_slug}.md"
        file_path = self.output_dir / filename

        # Format and write content
        formatted_content = self._format_markdown(content, topic, date)
        file_path.write_text(formatted_content)

        return str(file_path)
