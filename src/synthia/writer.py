"""Writing system for long-form content generation."""
from typing import Any

import anthropic


class Writer:
    """Generate long-form deep dive content."""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-6", target_words: int = 2000):
        """Initialize writer.

        Args:
            api_key: Anthropic API key
            model: Claude model to use
            target_words: Target word count for content
        """
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model
        self.target_words = target_words

    def _build_writing_prompt(self, research: dict[str, Any], reflection: dict[str, str]) -> str:
        """Build prompt for content generation.

        Args:
            research: Research bundle
            reflection: Reflection output

        Returns:
            Prompt string for Claude
        """
        sources_summary = "\n".join([
            f"- {source['title']}: {source['content'][:200]}..."
            for source in research["sources"]
        ])

        return f"""Write a deep dive essay about: {research['topic']}

Target audience: Organizational leaders and practitioners
Target length: ~{self.target_words} words
Format: Markdown with clear sections

Research synthesis:
{sources_summary}

Your reflection analysis:

Patterns identified:
{reflection['patterns']}

Connections found:
{reflection['connections']}

Implications:
{reflection['implications']}

Write a thoughtful, well-structured essay that:

1. **Introduction** - Frame the topic and why it matters to organizational leaders
2. **Research Synthesis** - Integrate key findings from the sources into a coherent narrative
3. **Reflection** - Explore the patterns, connections, and deeper questions
4. **Practical Insights** - Provide actionable recommendations and frameworks
5. **Conclusion** - Synthesize key takeaways

Write for practitioners who need to apply these ideas. Be specific, concrete, and avoid jargon.
Use examples and scenarios. Make it engaging and insightful."""

    def write(self, research: dict[str, Any], reflection: dict[str, str]) -> dict[str, str]:
        """Generate long-form content.

        Args:
            research: Research bundle
            reflection: Reflection output

        Returns:
            Content with title and body
        """
        prompt = self._build_writing_prompt(research, reflection)

        message = self.client.messages.create(
            model=self.model,
            max_tokens=4000,
            messages=[{"role": "user", "content": prompt}]
        )

        content = message.content[0].text

        # Extract title from first line if it's a heading
        lines = content.split("\n")
        title = research["topic"]

        if lines and lines[0].startswith("#"):
            title = lines[0].lstrip("#").strip()

        return {
            "title": title,
            "content": content,
        }
