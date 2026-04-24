"""Test publishing system."""
from datetime import datetime
from pathlib import Path


def test_publish_to_markdown(tmp_path):
    """Test publishing content to markdown file."""
    from synthia.publisher import Publisher

    content = {
        "title": "Test Deep Dive",
        "content": "# Test Deep Dive\n\nContent here",
    }

    publisher = Publisher(output_dir=str(tmp_path))
    file_path = publisher.publish(content, topic="test topic", date="2026-04-24")

    assert Path(file_path).exists()
    assert "2026-04-24" in file_path
    assert "test-topic" in file_path


def test_published_file_has_frontmatter():
    """Test that published files include frontmatter metadata."""
    from synthia.publisher import Publisher

    content = {
        "title": "Test Article",
        "content": "Content",
    }

    publisher = Publisher()
    output = publisher._format_markdown(content, topic="test", date="2026-04-24")

    assert "---" in output
    assert "title:" in output
    assert "date:" in output
    assert "topic:" in output
    assert "Test Article" in output
