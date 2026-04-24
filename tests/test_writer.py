"""Test writing system."""
from unittest.mock import Mock, patch


def test_write_deep_dive():
    """Test generating long-form content."""
    from synthia.writer import Writer

    research = {
        "topic": "systems thinking: feedback loops",
        "sources": [{"title": "Source 1", "content": "Content"}],
    }

    reflection = {
        "patterns": "Circular causality patterns",
        "connections": "Links to organizational learning",
        "implications": "Leaders should map feedback loops",
    }

    with patch('synthia.writer.anthropic.Anthropic') as mock_anthropic:
        mock_client = Mock()
        mock_response = Mock()
        mock_response.content = [Mock(text="# Feedback Loops\n\nContent here")]
        mock_client.messages.create.return_value = mock_response
        mock_anthropic.return_value = mock_client

        writer = Writer(api_key="test-key", model="claude-sonnet-4-6", target_words=2000)
        content = writer.write(research, reflection)

        assert content["title"] is not None
        assert content["content"] is not None
        assert len(content["content"]) > 0


def test_writing_prompt_includes_all_sections():
    """Test that writing prompt includes research and reflection."""
    from synthia.writer import Writer

    research = {"topic": "test", "sources": [{"title": "S1", "content": "C1"}]}
    reflection = {
        "patterns": "Pattern text",
        "connections": "Connection text",
        "implications": "Implication text",
    }

    with patch('synthia.writer.anthropic.Anthropic'):
        writer = Writer(api_key="test-key", target_words=2000)
        prompt = writer._build_writing_prompt(research, reflection)

        assert "test" in prompt
        assert "Pattern text" in prompt
        assert "Connection text" in prompt
        assert "Implication text" in prompt
        assert "2000" in prompt
