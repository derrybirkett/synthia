"""Test research pipeline."""
from unittest.mock import Mock, patch


def test_search_returns_sources():
    """Test that search returns relevant sources."""
    from synthia.research import Researcher

    researcher = Researcher(max_sources=5)

    with patch('synthia.research.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "results": [
                {"title": "Test Article", "href": "https://example.com/1", "body": "Content 1"},
                {"title": "Test Article 2", "href": "https://example.com/2", "body": "Content 2"},
            ]
        }
        mock_get.return_value = mock_response

        sources = researcher.search("organizational learning")

        assert len(sources) == 2
        assert sources[0]["title"] == "Test Article"
        assert sources[0]["url"] == "https://example.com/1"


def test_gather_research_for_topic():
    """Test gathering research for a specific topic."""
    from synthia.research import Researcher

    researcher = Researcher(max_sources=3)

    with patch.object(researcher, 'search') as mock_search:
        mock_search.return_value = [
            {"title": "Article 1", "url": "https://example.com/1", "content": "Content 1"},
            {"title": "Article 2", "url": "https://example.com/2", "content": "Content 2"},
        ]

        research = researcher.gather("systems thinking: feedback loops")

        assert len(research["sources"]) == 2
        assert research["topic"] == "systems thinking: feedback loops"
        assert "query_terms" in research
