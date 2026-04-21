# Claude + Codex Integration

A code generation pipeline that combines Anthropic Claude and OpenAI Codex. Claude plans a specification and reviews the result; Codex generates the code in between.

## Architecture

```
User Input (task string)
    │
    ▼
ClaudeAgent.plan()     → specification (max 1024 tokens)
    │
    ▼
CodexClient.generate() → raw code
    │
    ▼
ClaudeAgent.review()   → final reviewed code (max 2048 tokens)
    │
    ▼
CLI output via Rich
```

### Key classes

| Class | File | Responsibility |
|-------|------|----------------|
| `ClaudeAgent` | `src/claude_agent.py` | Wraps Anthropic API; exposes `plan(task)` and `review(task, code)` |
| `CodexClient` | `src/codex_client.py` | Wraps OpenAI Responses API; exposes `generate(spec)` |
| `Pipeline` | `src/pipeline.py` | Runs the three stages in sequence; returns a `PipelineResult` dataclass |
| CLI (`generate`) | `main.py` | Typer command; drives the pipeline with Rich spinners and formatted output |

`PipelineResult` fields: `task`, `spec`, `raw_code`, `review`.

## Environment variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | yes | — | Anthropic API key |
| `OPENAI_API_KEY` | yes | — | OpenAI API key |
| `CLAUDE_MODEL` | no | `claude-sonnet-4-6` | Claude model to use |
| `CODEX_MODEL` | no | `codex-mini-latest` | Codex model to use |

`load_dotenv()` is called in `main.py` before any imports from `src/`, so a `.env` file is sufficient for local development.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Fill in ANTHROPIC_API_KEY and OPENAI_API_KEY in .env
```

## Usage

```bash
# Run the full pipeline
python main.py "Implement binary search"

# Also print the generated specification
python main.py --show-spec "Implement binary search"

# Also print the raw code before review
python main.py --show-raw "Implement binary search"

# All intermediate outputs
python main.py --show-spec --show-raw "Implement binary search"

# Help
python main.py --help
```

## File structure

```
.
├── main.py              # CLI entry point (Typer + Rich)
├── src/
│   ├── __init__.py
│   ├── claude_agent.py  # Anthropic API client: plan() and review()
│   ├── codex_client.py  # OpenAI API client: generate()
│   └── pipeline.py      # Pipeline orchestrator and PipelineResult dataclass
├── requirements.txt
├── .env.example
└── CLAUDE.md
```

## Dependencies

- `anthropic >=0.40.0` — Anthropic Python SDK
- `openai >=1.50.0` — OpenAI Python SDK (uses `client.responses.create`)
- `typer >=0.12.0` — CLI framework
- `rich >=13.0.0` — Terminal formatting and Markdown rendering
- `python-dotenv >=1.0.0` — `.env` loading

## Development conventions

- **Commit style:** Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, etc.)
- **Python style:** PEP 8; type hints on public function signatures
- **System prompts** are module-level string constants (`PLAN_SYSTEM_PROMPT`, `REVIEW_SYSTEM_PROMPT`, `SYSTEM_PROMPT`) — keep them immutable and clearly named
- **No test suite or linting config exists yet.** When adding tests, use `pytest`. When adding linting, use `ruff` or `flake8`.
- **Error handling:** API clients raise exceptions on failure; the CLI does not currently catch them — add handling at the `main.py` level if needed
- **No build system** (no `setup.py` / `pyproject.toml`); run directly with `python main.py`

## Extending the pipeline

- To swap in a different code-generation model, change `CODEX_MODEL` in `.env` or subclass `CodexClient`
- To add a new pipeline stage, add a method to the relevant client class, update `Pipeline.run()`, and add the new field to `PipelineResult`
- The `Pipeline.run()` method is the programmatic entry point; `main.py` is only the CLI wrapper
