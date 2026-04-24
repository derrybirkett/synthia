"""Test pipeline orchestration."""
from unittest.mock import Mock, patch
from datetime import datetime


def test_pipeline_executes_all_stages():
    """Test that pipeline runs all stages in order."""
    from synthia.pipeline import Pipeline
    from synthia.config import Config

    with patch('synthia.pipeline.TopicSelector') as mock_selector, \
         patch('synthia.pipeline.Researcher') as mock_researcher, \
         patch('synthia.pipeline.ReflectionEngine') as mock_reflection, \
         patch('synthia.pipeline.Writer') as mock_writer, \
         patch('synthia.pipeline.Publisher') as mock_publisher, \
         patch('synthia.pipeline.TopicState') as mock_state:

        # Mock all components
        mock_selector.return_value.select_topic.return_value = "test topic"
        mock_researcher.return_value.gather.return_value = {
            "topic": "test topic",
            "sources": [],
        }
        mock_reflection.return_value.reflect.return_value = {
            "patterns": "p",
            "connections": "c",
            "implications": "i",
        }
        mock_writer.return_value.write.return_value = {
            "title": "Test",
            "content": "Content",
        }
        mock_publisher.return_value.publish.return_value = "/path/to/file.md"

        # Mock config
        mock_config = Mock(spec=Config)
        mock_config.anthropic_api_key = "test-key"
        mock_config.topics = {"focus_areas": ["test"], "state_file": "state.json"}
        mock_config.research = {"max_sources": 10}
        mock_config.writing = {"model": "claude-sonnet-4-6", "target_word_count": 2000}
        mock_config.publishing = {"output_dir": "output"}

        pipeline = Pipeline(mock_config)
        result = pipeline.run()

        assert result["success"] is True
        assert result["topic"] == "test topic"
        assert result["output_file"] == "/path/to/file.md"


def test_pipeline_saves_state_after_completion():
    """Test that pipeline saves topic state after successful run."""
    from synthia.pipeline import Pipeline
    from synthia.config import Config

    with patch('synthia.pipeline.TopicSelector') as mock_selector, \
         patch('synthia.pipeline.Researcher') as mock_researcher, \
         patch('synthia.pipeline.ReflectionEngine') as mock_reflection, \
         patch('synthia.pipeline.Writer') as mock_writer, \
         patch('synthia.pipeline.Publisher') as mock_publisher, \
         patch('synthia.pipeline.TopicState') as mock_state:

        mock_selector.return_value.select_topic.return_value = "test topic"
        mock_researcher.return_value.gather.return_value = {"topic": "test", "sources": []}
        mock_reflection.return_value.reflect.return_value = {"patterns": "", "connections": "", "implications": ""}
        mock_writer.return_value.write.return_value = {"title": "T", "content": "C"}
        mock_publisher.return_value.publish.return_value = "/path"

        mock_state_instance = Mock()
        mock_state.return_value = mock_state_instance

        mock_config = Mock(spec=Config)
        mock_config.anthropic_api_key = "test-key"
        mock_config.topics = {"focus_areas": ["test"], "state_file": "state.json"}
        mock_config.research = {"max_sources": 10}
        mock_config.writing = {"model": "claude-sonnet-4-6", "target_word_count": 2000}
        mock_config.publishing = {"output_dir": "output"}

        pipeline = Pipeline(mock_config)
        pipeline.run()

        mock_state_instance.add_explored_topic.assert_called_once()
        mock_state_instance.save.assert_called_once()
