"""Pipeline orchestration for Synthia."""
from datetime import datetime
from typing import Any

from synthia.config import Config
from synthia.state import TopicState
from synthia.topic_selector import TopicSelector
from synthia.research import Researcher
from synthia.reflection import ReflectionEngine
from synthia.writer import Writer
from synthia.publisher import Publisher


class Pipeline:
    """Orchestrate the full research → reflection → writing → publishing pipeline."""

    def __init__(self, config: Config):
        """Initialize pipeline with configuration.

        Args:
            config: Synthia configuration
        """
        self.config = config

        # Initialize components
        self.state = TopicState(state_file=config.topics.get("state_file"))
        self.topic_selector = TopicSelector(
            focus_areas=config.topics.get("focus_areas", []),
            state=self.state,
        )
        self.researcher = Researcher(max_sources=config.research.get("max_sources", 10))
        self.reflection_engine = ReflectionEngine(
            api_key=config.anthropic_api_key,
            model=config.writing.get("model", "claude-sonnet-4-6"),
        )
        self.writer = Writer(
            api_key=config.anthropic_api_key,
            model=config.writing.get("model", "claude-sonnet-4-6"),
            target_words=config.writing.get("target_word_count", 2000),
        )
        self.publisher = Publisher(output_dir=config.publishing.get("output_dir", "output"))

    def run(self) -> dict[str, Any]:
        """Execute the full pipeline.

        Returns:
            Result dictionary with success status, topic, and output file
        """
        # 1. Select topic
        topic = self.topic_selector.select_topic()
        print(f"Selected topic: {topic}")

        # 2. Research
        print("Gathering research...")
        research = self.researcher.gather(topic)
        print(f"Found {len(research['sources'])} sources")

        # 3. Reflect
        print("Generating reflection...")
        reflection = self.reflection_engine.reflect(research)

        # 4. Write
        print("Writing content...")
        content = self.writer.write(research, reflection)

        # 5. Publish
        print("Publishing...")
        today = datetime.now().strftime("%Y-%m-%d")
        output_file = self.publisher.publish(content, topic=topic, date=today)
        print(f"Published to: {output_file}")

        # 6. Save state
        self.state.add_explored_topic(topic, today)
        self.state.save()

        return {
            "success": True,
            "topic": topic,
            "output_file": output_file,
            "date": today,
        }
