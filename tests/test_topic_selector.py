"""Test topic selection."""
import pytest


def test_select_topic_from_focus_areas():
    """Test selecting a topic from configured focus areas."""
    from synthia.topic_selector import TopicSelector
    from synthia.state import TopicState

    focus_areas = ["organizational learning", "systems thinking", "adaptive capacity"]
    state = TopicState()
    selector = TopicSelector(focus_areas=focus_areas, state=state)

    topic = selector.select_topic()

    assert topic is not None
    assert any(area in topic.lower() for area in focus_areas)


def test_avoid_recently_explored_topics():
    """Test that recently explored topics are avoided."""
    from synthia.topic_selector import TopicSelector
    from synthia.state import TopicState

    focus_areas = ["organizational learning", "systems thinking"]
    state = TopicState()
    state.add_explored_topic("organizational learning: double-loop learning in crisis situations", "2026-04-20")

    selector = TopicSelector(focus_areas=focus_areas, state=state)

    # Generate multiple topics - none should be too similar to recent one
    topics = [selector.select_topic() for _ in range(5)]

    # At least some should avoid "organizational learning"
    non_org_learning = [t for t in topics if "organizational learning" not in t.lower()]
    assert len(non_org_learning) > 0


def test_topic_has_specific_angle():
    """Test that selected topics have specific angles, not just broad areas."""
    from synthia.topic_selector import TopicSelector
    from synthia.state import TopicState

    focus_areas = ["organizational learning"]
    state = TopicState()
    selector = TopicSelector(focus_areas=focus_areas, state=state)

    topic = selector.select_topic()

    # Topic should be more specific than just the focus area
    assert topic != "organizational learning"
    assert len(topic.split()) >= 3  # At least 3 words for specificity
