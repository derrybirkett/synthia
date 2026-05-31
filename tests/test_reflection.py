"""Test reflection engine."""
from unittest.mock import Mock, patch


def test_reflect_on_research():
    """Test generating reflections from research sources."""
    from synthia.reflection import ReflectionEngine

    research = {
        "topic": "systems thinking: feedback loops",
        "sources": [
            {"title": "Source 1", "content": "Feedback loops are circular."},
            {"title": "Source 2", "content": "Reinforcing vs balancing loops."},
        ],
    }

    with patch('synthia.reflection.anthropic.Anthropic') as mock_anthropic:
        mock_client = Mock()
        mock_response = Mock()
        mock_response.content = [Mock(text="Key patterns: circular causality, loop types")]
        mock_client.messages.create.return_value = mock_response
        mock_anthropic.return_value = mock_client

        engine = ReflectionEngine(api_key="test-key", model="claude-sonnet-4-6")
        reflection = engine.reflect(research)

        assert "patterns" in reflection
        assert "connections" in reflection
        assert "implications" in reflection


def test_reflection_prompt_structure():
    """Test that reflection prompt includes all research sources."""
    from synthia.reflection import ReflectionEngine

    research = {
        "topic": "test topic",
        "sources": [
            {"title": "Source 1", "content": "Content 1"},
            {"title": "Source 2", "content": "Content 2"},
        ],
    }

    with patch('synthia.reflection.anthropic.Anthropic'):
        engine = ReflectionEngine(api_key="test-key", model="claude-sonnet-4-6")
        prompt = engine._build_reflection_prompt(research)

        assert "test topic" in prompt
        assert "Source 1" in prompt
        assert "Content 1" in prompt
        assert "Source 2" in prompt
        assert "patterns" in prompt.lower()
