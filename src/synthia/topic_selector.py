"""Topic selection for weekly deep dives."""
import random
from typing import Optional

from synthia.state import TopicState


class TopicSelector:
    """Select topics for deep dive exploration."""

    # Specific angles for each focus area
    TOPIC_ANGLES = {
        "organizational learning": [
            "double-loop learning in crisis situations",
            "single-loop vs double-loop learning patterns",
            "learning from failures without blame culture",
            "knowledge transfer across organizational boundaries",
            "unlearning outdated mental models",
            "distributed learning in remote organizations",
        ],
        "systems thinking": [
            "feedback loops in organizational behavior",
            "leverage points for systemic change",
            "unintended consequences of local optimization",
            "systems archetypes in organizational dynamics",
            "mapping causal loops in decision-making",
            "emergence in complex organizational systems",
        ],
        "adaptive capacity": [
            "building organizational resilience",
            "sensing and responding to weak signals",
            "balancing exploration and exploitation",
            "psychological safety as adaptive infrastructure",
            "distributed decision-making authority",
            "organizational memory and institutional knowledge",
        ],
        "learning organizations": [
            "shared mental models and team learning",
            "personal mastery in collective contexts",
            "systems thinking as organizational competence",
            "generative vs adaptive learning",
            "learning organization design patterns",
            "measuring organizational learning capacity",
        ],
    }

    def __init__(self, focus_areas: list[str], state: TopicState):
        """Initialize topic selector.

        Args:
            focus_areas: List of focus areas from configuration
            state: Topic state tracker
        """
        self.focus_areas = focus_areas
        self.state = state

    def select_topic(self) -> str:
        """Select a topic for this week's deep dive.

        Returns:
            A specific topic angle combining focus area with specific question
        """
        # Build pool of potential topics
        potential_topics = []

        for area in self.focus_areas:
            if area in self.TOPIC_ANGLES:
                for angle in self.TOPIC_ANGLES[area]:
                    topic = f"{area}: {angle}"
                    # Skip if explored in last 90 days
                    if not self.state.is_recently_explored(topic, days=90):
                        potential_topics.append(topic)

        # If all topics recently explored, just pick from all
        if not potential_topics:
            potential_topics = [
                f"{area}: {angle}"
                for area in self.focus_areas
                if area in self.TOPIC_ANGLES
                for angle in self.TOPIC_ANGLES[area]
            ]

        return random.choice(potential_topics)
