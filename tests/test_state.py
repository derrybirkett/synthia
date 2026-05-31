"""Test state management."""
import json
from pathlib import Path


def test_save_and_load_state(tmp_path):
    """Test saving and loading topic state."""
    from synthia.state import TopicState

    state_file = tmp_path / "state.json"
    state = TopicState(state_file=str(state_file))

    state.add_explored_topic("organizational learning", "2026-04-24")
    state.save()

    # Load in new instance
    state2 = TopicState(state_file=str(state_file))
    topics = state2.get_explored_topics()

    assert "organizational learning" in topics
    assert topics["organizational learning"] == "2026-04-24"


def test_check_topic_recently_explored():
    """Test checking if topic was recently explored."""
    from synthia.state import TopicState

    state = TopicState()
    state.add_explored_topic("test topic", "2026-04-01")

    assert state.is_recently_explored("test topic", days=30)
    assert not state.is_recently_explored("test topic", days=7)
    assert not state.is_recently_explored("new topic", days=30)
