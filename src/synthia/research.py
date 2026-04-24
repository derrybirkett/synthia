"""Research pipeline for gathering sources."""
import requests
from typing import Any


class Researcher:
    """Gather research sources via web search."""

    DUCKDUCKGO_API = "https://api.duckduckgo.com/"

    def __init__(self, max_sources: int = 10):
        """Initialize researcher.

        Args:
            max_sources: Maximum number of sources to gather
        """
        self.max_sources = max_sources

    def search(self, query: str) -> list[dict[str, str]]:
        """Search for sources using DuckDuckGo.

        Args:
            query: Search query

        Returns:
            List of sources with title, url, and content
        """
        params = {
            "q": query,
            "format": "json",
            "no_html": 1,
        }

        response = requests.get(self.DUCKDUCKGO_API, params=params)
        response.raise_for_status()

        data = response.json()
        sources = []

        # DuckDuckGo instant answer API returns related topics
        for result in data.get("results", [])[:self.max_sources]:
            sources.append({
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "content": result.get("body", ""),
            })

        return sources

    def gather(self, topic: str) -> dict[str, Any]:
        """Gather research for a specific topic.

        Args:
            topic: Topic to research

        Returns:
            Research bundle with topic, query terms, and sources
        """
        # Extract key terms for search
        query_terms = topic.split(": ")[-1] if ": " in topic else topic

        sources = self.search(query_terms)

        return {
            "topic": topic,
            "query_terms": query_terms,
            "sources": sources,
        }
