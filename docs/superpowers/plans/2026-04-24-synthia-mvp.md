# Synthia MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an autonomous agent that researches, reflects on, and writes weekly deep dives about organizational learning and systems thinking.

**Architecture:** Simple pipeline: scheduler triggers weekly cycle → topic selector chooses what to explore → research pipeline gathers sources via web search → reflection engine uses LLM to identify patterns → writing system produces long-form content → publishing outputs markdown files.

**Tech Stack:** Python 3.11+, Anthropic Claude API (for reflection/writing), requests (for web search API), schedule (for automation), pytest (for testing)

---

## File Structure

This implementation creates a focused set of files following the minimum code principle:

**Core Pipeline:**
- `src/synthia/pipeline.py` - Main pipeline orchestration
- `src/synthia/scheduler.py` - Weekly scheduling logic
- `src/synthia/topic_selector.py` - Topic selection with state tracking
- `src/synthia/research.py` - Web research and source gathering
- `src/synthia/reflection.py` - Pattern identification and connection making
- `src/synthia/writer.py` - Long-form content generation
- `src/synthia/publisher.py` - Markdown file output

**Configuration & State:**
- `src/synthia/config.py` - Configuration management
- `src/synthia/state.py` - State tracking for topics and history
- `config.yaml` - Runtime configuration
- `.env.example` - Environment variable template

**Infrastructure:**
- `src/synthia/__init__.py` - Package initialization
- `src/synthia/main.py` - Entry point
- `pyproject.toml` - Project dependencies
- `tests/` - Test suite mirroring src structure

**Output:**
- `output/` - Published deep dives

---

### Task 1: Project Setup and Configuration

**Files:**
- Create: `pyproject.toml`
- Create: `src/synthia/__init__.py`
- Create: `config.yaml`
- Create: `.env.example`
- Create: `.gitignore`

- [ ] **Step 1: Write test for package import**

Create: `tests/test_package.py`

```python
"""Test basic package structure."""

def test_package_imports():
    """Verify package can be imported."""
    import synthia
    assert synthia.__version__ is not None
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_package.py::test_package_imports -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia'"

- [ ] **Step 3: Create project structure**

Create: `pyproject.toml`

```toml
[build-system]
requires = ["setuptools>=68.0"]
build-backend = "setuptools.build_meta"

[project]
name = "synthia"
version = "0.1.0"
description = "Autonomous agent for researching and writing about organizational learning and systems thinking"
requires-python = ">=3.11"
dependencies = [
    "anthropic>=0.34.0",
    "requests>=2.31.0",
    "pyyaml>=6.0.1",
    "schedule>=1.2.0",
    "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "black>=23.7.0",
    "ruff>=0.0.285",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]

[tool.black]
line-length = 100
target-version = ['py311']

[tool.ruff]
line-length = 100
target-version = "py311"
```

Create: `src/synthia/__init__.py`

```python
"""Synthia: Autonomous research and writing agent for organizational learning."""

__version__ = "0.1.0"
```

Create: `config.yaml`

```yaml
# Synthia Configuration

# Scheduling
schedule:
  # Run every Monday at 9:00 AM
  day_of_week: "monday"
  time: "09:00"

# Topic Selection
topics:
  focus_areas:
    - "organizational learning"
    - "systems thinking"
    - "adaptive capacity"
    - "learning organizations"
  state_file: "data/topic_state.json"

# Research
research:
  max_sources: 10
  search_engine: "duckduckgo"  # No API key needed

# Writing
writing:
  model: "claude-sonnet-4-6"
  target_word_count: 2000
  sections:
    - "introduction"
    - "research_synthesis"
    - "reflection"
    - "practical_insights"
    - "conclusion"

# Publishing
publishing:
  output_dir: "output"
  format: "markdown"
```

Create: `.env.example`

```bash
# Anthropic API Key (required)
ANTHROPIC_API_KEY=your_api_key_here
```

Create: `.gitignore`

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# Environment variables
.env

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# Synthia specific
data/
output/
```

- [ ] **Step 4: Create data and output directories**

Run: `mkdir -p data output`

- [ ] **Step 5: Install package in development mode**

Run: `pip install -e ".[dev]"`

- [ ] **Step 6: Run test to verify it passes**

Run: `pytest tests/test_package.py::test_package_imports -v`
Expected: PASS

- [ ] **Step 7: Commit**

```bash
git add pyproject.toml src/synthia/__init__.py config.yaml .env.example .gitignore tests/test_package.py
git commit -m "feat: initialize Synthia project structure

Set up Python package with dependencies, configuration, and testing infrastructure.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 2: Configuration Management

**Files:**
- Create: `src/synthia/config.py`
- Create: `tests/test_config.py`

- [ ] **Step 1: Write test for config loading**

Create: `tests/test_config.py`

```python
"""Test configuration management."""
import os
from pathlib import Path
import pytest


def test_load_config_from_yaml(tmp_path):
    """Test loading configuration from YAML file."""
    from synthia.config import Config
    
    config_file = tmp_path / "config.yaml"
    config_file.write_text("""
schedule:
  day_of_week: "monday"
  time: "09:00"
topics:
  focus_areas:
    - "test area"
""")
    
    config = Config(config_path=str(config_file))
    assert config.schedule["day_of_week"] == "monday"
    assert config.topics["focus_areas"] == ["test area"]


def test_config_requires_anthropic_api_key():
    """Test that config validates required API key."""
    from synthia.config import Config
    
    os.environ.pop("ANTHROPIC_API_KEY", None)
    
    with pytest.raises(ValueError, match="ANTHROPIC_API_KEY"):
        Config()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_config.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.config'"

- [ ] **Step 3: Implement Config class**

Create: `src/synthia/config.py`

```python
"""Configuration management for Synthia."""
import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


class Config:
    """Manage Synthia configuration from YAML and environment variables."""

    def __init__(self, config_path: str = "config.yaml"):
        """Initialize configuration.
        
        Args:
            config_path: Path to YAML configuration file
            
        Raises:
            ValueError: If required environment variables are missing
            FileNotFoundError: If config file doesn't exist
        """
        load_dotenv()
        
        # Validate required environment variables
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        if not self.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required")
        
        # Load YAML configuration
        config_file = Path(config_path)
        if not config_file.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
        with open(config_file) as f:
            self._config = yaml.safe_load(f)
    
    @property
    def schedule(self) -> dict[str, Any]:
        """Get schedule configuration."""
        return self._config.get("schedule", {})
    
    @property
    def topics(self) -> dict[str, Any]:
        """Get topics configuration."""
        return self._config.get("topics", {})
    
    @property
    def research(self) -> dict[str, Any]:
        """Get research configuration."""
        return self._config.get("research", {})
    
    @property
    def writing(self) -> dict[str, Any]:
        """Get writing configuration."""
        return self._config.get("writing", {})
    
    @property
    def publishing(self) -> dict[str, Any]:
        """Get publishing configuration."""
        return self._config.get("publishing", {})
```

- [ ] **Step 4: Run test to verify it passes**

Run: `ANTHROPIC_API_KEY=test pytest tests/test_config.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/config.py tests/test_config.py
git commit -m "feat: add configuration management

Load config from YAML and validate environment variables.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 3: State Management for Topic Tracking

**Files:**
- Create: `src/synthia/state.py`
- Create: `tests/test_state.py`

- [ ] **Step 1: Write test for state persistence**

Create: `tests/test_state.py`

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_state.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.state'"

- [ ] **Step 3: Implement TopicState class**

Create: `src/synthia/state.py`

```python
"""State management for topic tracking."""
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional


class TopicState:
    """Track explored topics and their exploration dates."""

    def __init__(self, state_file: Optional[str] = None):
        """Initialize topic state.
        
        Args:
            state_file: Path to JSON state file. If None, state is not persisted.
        """
        self.state_file = Path(state_file) if state_file else None
        self._explored_topics: dict[str, str] = {}
        
        if self.state_file and self.state_file.exists():
            self._load()
    
    def _load(self) -> None:
        """Load state from file."""
        with open(self.state_file) as f:
            data = json.load(f)
            self._explored_topics = data.get("explored_topics", {})
    
    def save(self) -> None:
        """Save state to file."""
        if not self.state_file:
            return
        
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(self.state_file, "w") as f:
            json.dump({"explored_topics": self._explored_topics}, f, indent=2)
    
    def add_explored_topic(self, topic: str, date: str) -> None:
        """Add a topic with its exploration date.
        
        Args:
            topic: Topic name
            date: Date in YYYY-MM-DD format
        """
        self._explored_topics[topic] = date
    
    def get_explored_topics(self) -> dict[str, str]:
        """Get all explored topics with dates.
        
        Returns:
            Dictionary mapping topic names to exploration dates
        """
        return self._explored_topics.copy()
    
    def is_recently_explored(self, topic: str, days: int = 90) -> bool:
        """Check if topic was explored within the given timeframe.
        
        Args:
            topic: Topic name to check
            days: Number of days to consider as "recent"
            
        Returns:
            True if topic was explored within the timeframe, False otherwise
        """
        if topic not in self._explored_topics:
            return False
        
        explored_date = datetime.fromisoformat(self._explored_topics[topic])
        cutoff_date = datetime.now() - timedelta(days=days)
        
        return explored_date > cutoff_date
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_state.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/state.py tests/test_state.py
git commit -m "feat: add topic state management

Track explored topics and dates to avoid repetition.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 4: Topic Selection

**Files:**
- Create: `src/synthia/topic_selector.py`
- Create: `tests/test_topic_selector.py`

- [ ] **Step 1: Write test for topic selection**

Create: `tests/test_topic_selector.py`

```python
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
    state.add_explored_topic("organizational learning double-loop feedback", "2026-04-20")
    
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_topic_selector.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.topic_selector'"

- [ ] **Step 3: Implement TopicSelector class**

Create: `src/synthia/topic_selector.py`

```python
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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_topic_selector.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/topic_selector.py tests/test_topic_selector.py
git commit -m "feat: add topic selection with state awareness

Select specific topic angles and avoid recent repetition.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 5: Research Pipeline (Web Search)

**Files:**
- Create: `src/synthia/research.py`
- Create: `tests/test_research.py`

- [ ] **Step 1: Write test for research gathering**

Create: `tests/test_research.py`

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_research.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.research'"

- [ ] **Step 3: Implement Researcher class**

Create: `src/synthia/research.py`

```python
"""Research pipeline for gathering sources."""
import requests
from typing import Any


class Researcher:
    """Gather research sources via web search."""

    DUCKDUCKGO_API = "https://api.duckduckgo.com/"

    def __init__(self, max_sources: int = 10):
        """Initialize researcher.
        
        Args:
            max_sources: Maximum number of sources to gather
        """
        self.max_sources = max_sources
    
    def search(self, query: str) -> list[dict[str, str]]:
        """Search for sources using DuckDuckGo.
        
        Args:
            query: Search query
            
        Returns:
            List of sources with title, url, and content
        """
        params = {
            "q": query,
            "format": "json",
            "no_html": 1,
        }
        
        response = requests.get(self.DUCKDUCKGO_API, params=params)
        response.raise_for_status()
        
        data = response.json()
        sources = []
        
        # DuckDuckGo instant answer API returns related topics
        for result in data.get("results", [])[:self.max_sources]:
            sources.append({
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "content": result.get("body", ""),
            })
        
        return sources
    
    def gather(self, topic: str) -> dict[str, Any]:
        """Gather research for a specific topic.
        
        Args:
            topic: Topic to research
            
        Returns:
            Research bundle with topic, query terms, and sources
        """
        # Extract key terms for search
        query_terms = topic.split(": ")[-1] if ": " in topic else topic
        
        sources = self.search(query_terms)
        
        return {
            "topic": topic,
            "query_terms": query_terms,
            "sources": sources,
        }
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_research.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/research.py tests/test_research.py
git commit -m "feat: add research pipeline with web search

Gather sources using DuckDuckGo API for topic research.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 6: Reflection Engine (LLM-based)

**Files:**
- Create: `src/synthia/reflection.py`
- Create: `tests/test_reflection.py`

- [ ] **Step 1: Write test for reflection generation**

Create: `tests/test_reflection.py`

```python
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
    
    engine = ReflectionEngine(api_key="test-key", model="claude-sonnet-4-6")
    
    with patch('synthia.reflection.anthropic.Anthropic') as mock_anthropic:
        mock_client = Mock()
        mock_response = Mock()
        mock_response.content = [Mock(text="Key patterns: circular causality, loop types")]
        mock_client.messages.create.return_value = mock_response
        mock_anthropic.return_value = mock_client
        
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
    
    engine = ReflectionEngine(api_key="test-key", model="claude-sonnet-4-6")
    prompt = engine._build_reflection_prompt(research)
    
    assert "test topic" in prompt
    assert "Source 1" in prompt
    assert "Content 1" in prompt
    assert "Source 2" in prompt
    assert "patterns" in prompt.lower()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_reflection.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.reflection'"

- [ ] **Step 3: Implement ReflectionEngine class**

Create: `src/synthia/reflection.py`

```python
"""Reflection engine for identifying patterns and connections."""
from typing import Any

import anthropic


class ReflectionEngine:
    """Generate reflections from research using Claude."""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-6"):
        """Initialize reflection engine.
        
        Args:
            api_key: Anthropic API key
            model: Claude model to use
        """
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model
    
    def _build_reflection_prompt(self, research: dict[str, Any]) -> str:
        """Build prompt for reflection generation.
        
        Args:
            research: Research bundle with topic and sources
            
        Returns:
            Prompt string for Claude
        """
        sources_text = "\n\n".join([
            f"Source: {source['title']}\n{source['content']}"
            for source in research["sources"]
        ])
        
        return f"""You are analyzing research about: {research['topic']}

Research sources:

{sources_text}

Analyze this research and identify:

1. **Patterns**: What recurring themes, concepts, or dynamics appear across sources?
2. **Connections**: How do these ideas relate to each other? What non-obvious links exist?
3. **Implications**: What does this mean for organizational leaders? What questions does it raise?

Focus on insights that would help practitioners understand and apply these concepts.
Be specific and concrete. Avoid generic observations."""
    
    def reflect(self, research: dict[str, Any]) -> dict[str, str]:
        """Generate reflection from research sources.
        
        Args:
            research: Research bundle with topic and sources
            
        Returns:
            Reflection with patterns, connections, and implications
        """
        prompt = self._build_reflection_prompt(research)
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        response_text = message.content[0].text
        
        # Parse response into sections
        # Simple parsing - look for section headers
        sections = {"patterns": "", "connections": "", "implications": ""}
        current_section = None
        
        for line in response_text.split("\n"):
            line_lower = line.lower().strip()
            if "pattern" in line_lower and line_lower.startswith(("1.", "**", "#")):
                current_section = "patterns"
            elif "connection" in line_lower and line_lower.startswith(("2.", "**", "#")):
                current_section = "connections"
            elif "implication" in line_lower and line_lower.startswith(("3.", "**", "#")):
                current_section = "implications"
            elif current_section:
                sections[current_section] += line + "\n"
        
        return {
            "patterns": sections["patterns"].strip(),
            "connections": sections["connections"].strip(),
            "implications": sections["implications"].strip(),
        }
```

- [ ] **Step 4: Run test to verify it passes**

Run: `ANTHROPIC_API_KEY=test pytest tests/test_reflection.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/reflection.py tests/test_reflection.py
git commit -m "feat: add reflection engine using Claude

Analyze research to identify patterns, connections, and implications.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 7: Writing System (Long-form Content)

**Files:**
- Create: `src/synthia/writer.py`
- Create: `tests/test_writer.py`

- [ ] **Step 1: Write test for content generation**

Create: `tests/test_writer.py`

```python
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
    
    writer = Writer(api_key="test-key", model="claude-sonnet-4-6", target_words=2000)
    
    with patch('synthia.writer.anthropic.Anthropic') as mock_anthropic:
        mock_client = Mock()
        mock_response = Mock()
        mock_response.content = [Mock(text="# Feedback Loops\n\nContent here")]
        mock_client.messages.create.return_value = mock_response
        mock_anthropic.return_value = mock_client
        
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
    
    writer = Writer(api_key="test-key", target_words=2000)
    prompt = writer._build_writing_prompt(research, reflection)
    
    assert "test" in prompt
    assert "Pattern text" in prompt
    assert "Connection text" in prompt
    assert "Implication text" in prompt
    assert "2000" in prompt
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_writer.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.writer'"

- [ ] **Step 3: Implement Writer class**

Create: `src/synthia/writer.py`

```python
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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `ANTHROPIC_API_KEY=test pytest tests/test_writer.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/writer.py tests/test_writer.py
git commit -m "feat: add writing system for long-form content

Generate structured deep dive essays from research and reflection.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 8: Publishing System

**Files:**
- Create: `src/synthia/publisher.py`
- Create: `tests/test_publisher.py`

- [ ] **Step 1: Write test for publishing**

Create: `tests/test_publisher.py`

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_publisher.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.publisher'"

- [ ] **Step 3: Implement Publisher class**

Create: `src/synthia/publisher.py`

```python
"""Publishing system for outputting content."""
from datetime import datetime
from pathlib import Path
from typing import Any


class Publisher:
    """Publish content to markdown files."""

    def __init__(self, output_dir: str = "output"):
        """Initialize publisher.
        
        Args:
            output_dir: Directory for output files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def _format_markdown(self, content: dict[str, str], topic: str, date: str) -> str:
        """Format content with frontmatter.
        
        Args:
            content: Content with title and body
            topic: Original topic
            date: Publication date
            
        Returns:
            Formatted markdown with frontmatter
        """
        frontmatter = f"""---
title: "{content['title']}"
date: {date}
topic: "{topic}"
author: Synthia
---

"""
        return frontmatter + content["content"]
    
    def publish(self, content: dict[str, str], topic: str, date: str) -> str:
        """Publish content to markdown file.
        
        Args:
            content: Content with title and body
            topic: Original topic
            date: Publication date in YYYY-MM-DD format
            
        Returns:
            Path to published file
        """
        # Create filename from date and topic
        topic_slug = topic.lower().replace(" ", "-").replace(":", "")
        filename = f"{date}-{topic_slug}.md"
        file_path = self.output_dir / filename
        
        # Format and write content
        formatted_content = self._format_markdown(content, topic, date)
        file_path.write_text(formatted_content)
        
        return str(file_path)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_publisher.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/publisher.py tests/test_publisher.py
git commit -m "feat: add publishing system for markdown output

Output content to dated markdown files with frontmatter.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 9: Pipeline Orchestration

**Files:**
- Create: `src/synthia/pipeline.py`
- Create: `tests/test_pipeline.py`

- [ ] **Step 1: Write test for pipeline execution**

Create: `tests/test_pipeline.py`

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_pipeline.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.pipeline'"

- [ ] **Step 3: Implement Pipeline class**

Create: `src/synthia/pipeline.py`

```python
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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_pipeline.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/pipeline.py tests/test_pipeline.py
git commit -m "feat: add pipeline orchestration

Coordinate all stages from topic selection through publishing.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 10: Scheduler for Weekly Automation

**Files:**
- Create: `src/synthia/scheduler.py`
- Create: `tests/test_scheduler.py`

- [ ] **Step 1: Write test for scheduler**

Create: `tests/test_scheduler.py`

```python
"""Test scheduler."""
from unittest.mock import Mock, patch


def test_scheduler_parses_config():
    """Test scheduler parses day and time from config."""
    from synthia.scheduler import Scheduler
    
    schedule_config = {"day_of_week": "monday", "time": "09:00"}
    mock_pipeline = Mock()
    
    scheduler = Scheduler(schedule_config=schedule_config, pipeline=mock_pipeline)
    
    assert scheduler.day_of_week == "monday"
    assert scheduler.time == "09:00"


def test_scheduler_runs_pipeline_on_schedule():
    """Test that scheduler executes pipeline."""
    from synthia.scheduler import Scheduler
    
    schedule_config = {"day_of_week": "monday", "time": "09:00"}
    mock_pipeline = Mock()
    
    scheduler = Scheduler(schedule_config=schedule_config, pipeline=mock_pipeline)
    
    # Manually trigger the scheduled job
    scheduler._run_pipeline()
    
    mock_pipeline.run.assert_called_once()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_scheduler.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.scheduler'"

- [ ] **Step 3: Implement Scheduler class**

Create: `src/synthia/scheduler.py`

```python
"""Scheduler for weekly pipeline execution."""
import time
from typing import Any

import schedule

from synthia.pipeline import Pipeline


class Scheduler:
    """Schedule weekly pipeline execution."""

    def __init__(self, schedule_config: dict[str, Any], pipeline: Pipeline):
        """Initialize scheduler.
        
        Args:
            schedule_config: Schedule configuration with day_of_week and time
            pipeline: Pipeline instance to execute
        """
        self.day_of_week = schedule_config.get("day_of_week", "monday")
        self.time = schedule_config.get("time", "09:00")
        self.pipeline = pipeline
    
    def _run_pipeline(self) -> None:
        """Execute the pipeline."""
        print(f"Running scheduled pipeline at {self.time} on {self.day_of_week}")
        try:
            result = self.pipeline.run()
            print(f"Pipeline completed successfully: {result}")
        except Exception as e:
            print(f"Pipeline failed: {e}")
    
    def start(self) -> None:
        """Start the scheduler loop."""
        # Schedule the job
        day_method = getattr(schedule.every(), self.day_of_week)
        day_method.at(self.time).do(self._run_pipeline)
        
        print(f"Scheduler started: will run every {self.day_of_week} at {self.time}")
        
        # Run the scheduler loop
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_scheduler.py -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/synthia/scheduler.py tests/test_scheduler.py
git commit -m "feat: add scheduler for weekly automation

Schedule pipeline execution on configured day and time.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 11: Main Entry Point

**Files:**
- Create: `src/synthia/main.py`
- Create: `tests/test_main.py`

- [ ] **Step 1: Write test for main execution modes**

Create: `tests/test_main.py`

```python
"""Test main entry point."""
from unittest.mock import Mock, patch
import sys


def test_main_run_once_mode():
    """Test running pipeline once without scheduling."""
    from synthia.main import main
    
    test_args = ["synthia", "--run-once"]
    
    with patch.object(sys, 'argv', test_args), \
         patch('synthia.main.Config') as mock_config, \
         patch('synthia.main.Pipeline') as mock_pipeline:
        
        mock_pipeline_instance = Mock()
        mock_pipeline.return_value = mock_pipeline_instance
        
        main()
        
        mock_pipeline_instance.run.assert_called_once()


def test_main_scheduled_mode():
    """Test starting scheduler for continuous operation."""
    from synthia.main import main
    
    test_args = ["synthia"]
    
    with patch.object(sys, 'argv', test_args), \
         patch('synthia.main.Config') as mock_config, \
         patch('synthia.main.Pipeline') as mock_pipeline, \
         patch('synthia.main.Scheduler') as mock_scheduler:
        
        mock_config_instance = Mock()
        mock_config_instance.schedule = {"day_of_week": "monday", "time": "09:00"}
        mock_config.return_value = mock_config_instance
        
        mock_scheduler_instance = Mock()
        mock_scheduler.return_value = mock_scheduler_instance
        mock_scheduler_instance.start.side_effect = KeyboardInterrupt  # Stop loop
        
        try:
            main()
        except KeyboardInterrupt:
            pass
        
        mock_scheduler_instance.start.assert_called_once()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_main.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'synthia.main'"

- [ ] **Step 3: Implement main entry point**

Create: `src/synthia/main.py`

```python
"""Main entry point for Synthia."""
import argparse
import sys

from synthia.config import Config
from synthia.pipeline import Pipeline
from synthia.scheduler import Scheduler


def main() -> None:
    """Run Synthia in scheduled or one-shot mode."""
    parser = argparse.ArgumentParser(
        description="Synthia: Autonomous research and writing about organizational learning"
    )
    parser.add_argument(
        "--run-once",
        action="store_true",
        help="Run pipeline once and exit (instead of scheduling)",
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to configuration file",
    )
    
    args = parser.parse_args()
    
    # Load configuration
    try:
        config = Config(config_path=args.config)
    except (ValueError, FileNotFoundError) as e:
        print(f"Configuration error: {e}")
        sys.exit(1)
    
    # Initialize pipeline
    pipeline = Pipeline(config)
    
    if args.run_once:
        # Run once and exit
        print("Running pipeline once...")
        result = pipeline.run()
        print(f"Complete: {result}")
    else:
        # Start scheduler
        print("Starting scheduled mode...")
        scheduler = Scheduler(schedule_config=config.schedule, pipeline=pipeline)
        try:
            scheduler.start()
        except KeyboardInterrupt:
            print("\nScheduler stopped")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_main.py -v`
Expected: PASS

- [ ] **Step 5: Add CLI entry point to pyproject.toml**

Modify: `pyproject.toml` - add scripts section

```toml
[project.scripts]
synthia = "synthia.main:main"
```

- [ ] **Step 6: Commit**

```bash
git add src/synthia/main.py tests/test_main.py pyproject.toml
git commit -m "feat: add main entry point with CLI

Support both scheduled and one-shot execution modes.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

### Task 12: Documentation

**Files:**
- Create: `README.md`
- Create: `docs/architecture.md`

- [ ] **Step 1: Write README**

Create: `README.md`

```markdown
# Synthia

> Autonomous agent for researching and writing about organizational learning and systems thinking

Synthia autonomously researches and writes weekly deep dives exploring how organizations learn, adapt, and evolve through systems thinking—synthesizing research, reflection, and practical insights for organizational leaders.

## Features

- **Autonomous Operation**: Runs on a weekly schedule without human intervention
- **Topic Selection**: Intelligently selects topics from focus areas while avoiding recent repetition
- **Research Pipeline**: Gathers sources via web search
- **Reflection Engine**: Uses Claude to identify patterns, connections, and implications
- **Writing System**: Generates long-form content (~2000 words) combining research, reflection, and practical insights
- **Publishing**: Outputs markdown files with frontmatter metadata

## Installation

```bash
# Clone repository
git clone <repository-url>
cd synthia

# Install in development mode
pip install -e ".[dev]"

# Copy environment template
cp .env.example .env

# Add your Anthropic API key to .env
# ANTHROPIC_API_KEY=your_key_here
```

## Configuration

Edit `config.yaml` to customize:

- **Schedule**: Day of week and time for weekly runs
- **Topics**: Focus areas and topic state file location
- **Research**: Maximum sources and search engine
- **Writing**: Claude model and target word count
- **Publishing**: Output directory and format

## Usage

### Scheduled Mode (Default)

Run continuously on configured schedule:

```bash
synthia
```

### One-Shot Mode

Run pipeline once and exit:

```bash
synthia --run-once
```

### Custom Config

Specify alternative configuration file:

```bash
synthia --config custom-config.yaml
```

## Output

Deep dives are published to the `output/` directory as markdown files:

```
output/
  2026-04-24-systems-thinking-feedback-loops.md
  2026-05-01-organizational-learning-double-loop.md
  ...
```

Each file includes frontmatter with title, date, topic, and author metadata.

## Architecture

Synthia follows a simple pipeline architecture:

```
Scheduler → Topic Selection → Research → Reflection → Writing → Publishing
```

See [docs/architecture.md](docs/architecture.md) for detailed component descriptions.

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=synthia --cov-report=html

# Run specific test file
pytest tests/test_pipeline.py -v
```

## Development

```bash
# Format code
black src/ tests/

# Lint
ruff src/ tests/
```

## Mission Statement

"Synthia autonomously researches and writes weekly deep dives exploring how organizations learn, adapt, and evolve through systems thinking—synthesizing research, reflection, and practical insights for organizational leaders."

## Design Principles

- **Minimum Code**: Use existing libraries, avoid premature abstractions
- **Clear Boundaries**: Each component has one responsibility
- **Thoughtful Development**: Every decision serves the mission
- **Simple & Maintainable**: Direct implementation of core loop

## License

[Specify license]
```

- [ ] **Step 2: Write architecture documentation**

Create: `docs/architecture.md`

```markdown
# Synthia Architecture

## Overview

Synthia is built as a linear pipeline with clear component boundaries. Each component does one thing well and passes its output to the next stage.

## Component Descriptions

### Config (`src/synthia/config.py`)

Loads configuration from `config.yaml` and validates environment variables. Provides typed access to all configuration sections.

**Dependencies**: `pyyaml`, `python-dotenv`

### State (`src/synthia/state.py`)

Tracks explored topics and their dates to avoid repetition. Persists state to JSON file.

**Dependencies**: None (stdlib only)

### Topic Selector (`src/synthia/topic_selector.py`)

Selects specific topic angles from configured focus areas. Maintains a library of topic angles for each focus area. Avoids topics explored within the last 90 days.

**Dependencies**: `state.py`

### Researcher (`src/synthia/research.py`)

Gathers research sources via DuckDuckGo search API. Returns structured research bundle with topic, query terms, and sources.

**Dependencies**: `requests`

### Reflection Engine (`src/synthia/reflection.py`)

Uses Claude to analyze research sources and identify patterns, connections, and implications. Structures output for the writing stage.

**Dependencies**: `anthropic`

### Writer (`src/synthia/writer.py`)

Generates long-form content (~2000 words) combining research synthesis, reflection, and practical insights. Uses Claude with structured prompting.

**Dependencies**: `anthropic`

### Publisher (`src/synthia/publisher.py`)

Outputs content to markdown files with frontmatter metadata. Creates dated files in output directory.

**Dependencies**: None (stdlib only)

### Pipeline (`src/synthia/pipeline.py`)

Orchestrates all stages in sequence. Initializes components, executes pipeline, saves state.

**Dependencies**: All component modules

### Scheduler (`src/synthia/scheduler.py`)

Schedules weekly pipeline execution. Uses `schedule` library for cron-like functionality.

**Dependencies**: `schedule`, `pipeline.py`

### Main (`src/synthia/main.py`)

CLI entry point. Supports both scheduled and one-shot modes. Handles argument parsing and error handling.

**Dependencies**: `config.py`, `pipeline.py`, `scheduler.py`

## Data Flow

```
1. Scheduler triggers pipeline at configured time
2. Topic Selector chooses topic using State
3. Researcher gathers sources for topic
4. Reflection Engine analyzes research
5. Writer generates content from research + reflection
6. Publisher outputs markdown file
7. Pipeline saves topic to State
```

## File Organization

```
synthia/
  src/synthia/          # Core package
    __init__.py
    config.py           # Configuration management
    state.py            # Topic state tracking
    topic_selector.py   # Topic selection logic
    research.py         # Research pipeline
    reflection.py       # Reflection engine (LLM)
    writer.py           # Writing system (LLM)
    publisher.py        # Publishing to markdown
    pipeline.py         # Pipeline orchestration
    scheduler.py        # Weekly scheduling
    main.py             # CLI entry point
  
  tests/                # Test suite (mirrors src/)
  docs/                 # Documentation
  config.yaml           # Runtime configuration
  .env                  # Environment variables
  data/                 # State persistence
  output/               # Published deep dives
```

## Design Decisions

### Minimum Code Principle

- Use existing APIs (DuckDuckGo, Anthropic) instead of building from scratch
- Single linear pipeline instead of complex orchestration
- Direct function calls instead of message queues or event systems
- Simple JSON for state instead of database

### LLM Usage

Claude is used for:
- Reflection: Analyzing research to identify patterns and connections
- Writing: Generating long-form content from research and reflection

NOT used for:
- Topic selection (uses predefined angles + random selection)
- Research gathering (uses web search API)
- Publishing (uses file I/O)

### Testing Strategy

- Unit tests for each component with mocking
- Integration tests would test full pipeline (not included in MVP)
- Manual testing: run `synthia --run-once` and review output

### Future Extensions

Possible additions maintaining the minimum code principle:
- Multiple research sources (APIs beyond DuckDuckGo)
- Publishing formats (HTML, PDF) beyond markdown
- Notification system (email/Slack when published)
- Topic suggestion system (learn from high-engagement topics)
```

- [ ] **Step 3: Commit documentation**

```bash
git add README.md docs/architecture.md
git commit -m "docs: add README and architecture documentation

Document installation, usage, architecture, and design decisions.

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```

---

## Self-Review Checklist

### Spec Coverage

Checking mission statement design requirements against implementation plan:

- ✅ **Autonomous operation**: Scheduler (Task 10) + Pipeline (Task 9)
- ✅ **Weekly rhythm**: Scheduler configured for weekly execution (Task 10)
- ✅ **Topic selection**: Topic selector with state tracking (Task 4 + Task 3)
- ✅ **Research pipeline**: Web search research (Task 5)
- ✅ **Reflection engine**: LLM-based pattern identification (Task 6)
- ✅ **Writing system**: Long-form content generation (Task 7)
- ✅ **Publishing**: Markdown output (Task 8)
- ✅ **Triple output mode**: Writing system structures content as research synthesis + reflection + practical insights (Task 7)
- ✅ **Minimum code principle**: Using existing libraries throughout, no premature abstractions
- ✅ **Configuration**: YAML config + environment variables (Task 1-2)

### Placeholder Scan

No TBD, TODO, or incomplete sections found. All code blocks are complete and runnable.

### Type Consistency

Checking method signatures and property names across tasks:

- `Config` properties consistently accessed via `.schedule`, `.topics`, etc. (Tasks 2, 9, 10)
- `TopicState` methods consistent: `add_explored_topic()`, `get_explored_topics()`, `is_recently_explored()` (Tasks 3, 4, 9)
- Research bundle structure consistent: `{"topic": str, "sources": list}` (Tasks 5, 6, 7, 9)
- Reflection structure consistent: `{"patterns": str, "connections": str, "implications": str}` (Tasks 6, 7, 9)
- Content structure consistent: `{"title": str, "content": str}` (Tasks 7, 8, 9)

All types and signatures are consistent across the plan.
