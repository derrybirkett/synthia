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
