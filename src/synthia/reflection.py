"""Reflection engine for identifying patterns and connections."""
from typing import Any

import anthropic


class ReflectionEngine:
    """Generate reflections from research using Claude."""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-6"):
        """Initialize reflection engine.

        Args:
            api_key: Anthropic API key
            model: Claude model to use
        """
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def _build_reflection_prompt(self, research: dict[str, Any]) -> str:
        """Build prompt for reflection generation.

        Args:
            research: Research bundle with topic and sources

        Returns:
            Prompt string for Claude
        """
        sources_text = "\n\n".join([
            f"Source: {source['title']}\n{source['content']}"
            for source in research["sources"]
        ])

        return f"""You are analyzing research about: {research['topic']}

Research sources:

{sources_text}

Analyze this research and identify:

1. **Patterns**: What recurring themes, concepts, or dynamics appear across sources?
2. **Connections**: How do these ideas relate to each other? What non-obvious links exist?
3. **Implications**: What does this mean for organizational leaders? What questions does it raise?

Focus on insights that would help practitioners understand and apply these concepts.
Be specific and concrete. Avoid generic observations."""

    def reflect(self, research: dict[str, Any]) -> dict[str, str]:
        """Generate reflection from research sources.

        Args:
            research: Research bundle with topic and sources

        Returns:
            Reflection with patterns, connections, and implications
        """
        prompt = self._build_reflection_prompt(research)

        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        response_text = message.content[0].text

        # Parse response into sections
        # Simple parsing - look for section headers
        sections = {"patterns": "", "connections": "", "implications": ""}
        current_section = None

        for line in response_text.split("\n"):
            line_lower = line.lower().strip()
            if "pattern" in line_lower and line_lower.startswith(("1.", "**", "#")):
                current_section = "patterns"
            elif "connection" in line_lower and line_lower.startswith(("2.", "**", "#")):
                current_section = "connections"
            elif "implication" in line_lower and line_lower.startswith(("3.", "**", "#")):
                current_section = "implications"
            elif current_section:
                sections[current_section] += line + "\n"

        return {
            "patterns": sections["patterns"].strip(),
            "connections": sections["connections"].strip(),
            "implications": sections["implications"].strip(),
        }
