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
