# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an mdBook project for documenting Europa Universalis 5 dynamic history events. The repository processes EU5 event source files and translates them into readable markdown documentation.

## Commands

### Extract Events

Extract events from DHE files into individual snippets:
```bash
# Extract all events
uv run python scripts/extract_events.py

# Extract specific country
uv run python scripts/extract_events.py "flavor_ARA.txt"

# Extract pattern
uv run python scripts/extract_events.py "flavor_F*.txt"
```

### Translate Events

Translate event snippets to markdown documentation:
```bash
# Setup: Copy .env.example to .env and configure your API key
cp .env.example .env
# Edit .env and set OPENAI_API_KEY

# Translate all events (using default prompt)
uv run python scripts/translate_events.py --prompt-file prompts/default_translation_prompt.txt

# Translate specific country
uv run python scripts/translate_events.py --prompt-file prompts/default_translation_prompt.txt --pattern ARA

# Force re-translation
uv run python scripts/translate_events.py --prompt-file prompts/default_translation_prompt.txt --force

# Use custom prompt
uv run python scripts/translate_events.py --prompt-file prompts/my_custom_prompt.txt

# Use more workers for faster translation (default: 4)
uv run python scripts/translate_events.py --prompt-file prompts/default_translation_prompt.txt --workers 8
```

### Build and Serve mdBook

Build the mdBook:
```bash
mdbook build
```

Serve the book locally:
```bash
mdbook serve
```

## Architecture

### Data Flow Pipeline

1. **Source Events** (`events/DHE/`) → flavor_*.txt files containing EU5 event definitions
2. **Extraction** (`scripts/extract_events.py`) → Parses events and splits into individual snippets
3. **Storage** (`temp/country/`) → Individual event files organized by country tag
4. **Translation** (`scripts/translate_events.py`) → Converts event code to markdown via OpenAI API
5. **Documentation** (`src/`) → Markdown files for mdBook
6. **Build** → Static website in `book/` directory

### Event File Structure

Event files in `events/DHE/` follow EU5's scripting format:
- Namespace declaration: `namespace = flavor_ara`
- Event definitions: `flavor_ara.1 = { ... }`
- Each event contains: type, title, desc, triggers, options, illustration_tags
- `dynamic_historical_event` block specifies tag, date range, monthly_chance

### Directory Organization

- `events/DHE/` - Original EU5 event files (flavor_TAG.txt)
- `scripts/` - Python processing scripts
- `temp/` - Intermediate event snippets (temp/COUNTRY/event_id.txt)
- `src/` - mdBook markdown sources
- `book/` - Generated static site (build artifact)

## Configuration

- Python: >=3.10
- Package manager: uv
- Book language: Chinese (zh)
- Dependencies:
  - `openai` - OpenAI API client
  - `python-dotenv` - Environment variable management

### Environment Variables

The translation script uses environment variables from `.env` file:

- `OPENAI_API_KEY` (required) - Your OpenAI API key
- `OPENAI_API_BASE` (optional) - API endpoint (default: https://api.openai.com/v1)
- `OPENAI_MODEL_NAME` (optional) - Model to use (default: gpt-4o-mini)

### Script Features

**extract_events.py:**
- Extracts events from flavor_*.txt files in events/DHE/
- Automatically detects namespace from each file (supports both `flavor_*` and custom namespaces like `ireland`)
- Handles uppercase, lowercase, and mixed-case country tags
- Supports glob patterns to filter files
- Outputs to temp/ directory by default

**translate_events.py:**
- Translates event code to Chinese markdown documentation
- Requires prompt template file via --prompt-file (default provided in prompts/)
- Memory check: skips already-translated events (use --force to override)
- Pattern matching for selective translation via --pattern
- Concurrent translation with configurable workers (default: 4, use --workers to adjust)
- Progress tracking with skip/translate counts
- Errors immediately if prompt file not found
