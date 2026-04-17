# Claude + Codex Integration

A code generation pipeline that chains Anthropic Claude and OpenAI Codex: Claude plans a specification, Codex generates code, Claude reviews the result. Developed and run within Claude Code.

## Architecture

```
User Input (task string)
    │
    ▼
ClaudeAgent.plan()      ─── Generates structured spec (architecture, data structures, edge cases)
    │
    ▼
CodexClient.generate()  ─── Generates Python code from spec
    │
    ▼
ClaudeAgent.review()    ─── Reviews code for correctness, edge cases, readability, bugs
    │
    ▼
Final output (rendered Markdown in terminal)
```

### Key classes

| Class | File | Responsibility |
|-------|------|---------------|
| `ClaudeAgent` | `src/claude_agent.py` | Wraps Anthropic SDK; exposes `plan(task)` and `review(task, code)` |
| `CodexClient` | `src/codex_client.py` | Wraps OpenAI SDK; exposes `generate(spec)` |
| `Pipeline` | `src/pipeline.py` | Orchestrates the three steps; returns `PipelineResult` dataclass |

`PipelineResult` fields: `task`, `spec`, `raw_code`, `review`.

## File Structure

```
.
├── main.py              # Typer CLI entry point (generate command)
├── src/
│   ├── __init__.py      # Empty package init
│   ├── claude_agent.py  # ClaudeAgent: plan() and review()
│   ├── codex_client.py  # CodexClient: generate()
│   └── pipeline.py      # Pipeline orchestration + PipelineResult
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set your API keys
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes | Anthropic API key |
| `OPENAI_API_KEY` | Yes | OpenAI API key |
| `CLAUDE_MODEL` | No | Claude model to use (default: `claude-sonnet-4-6`) |
| `CODEX_MODEL` | No | Codex model to use (default: `codex-mini-latest`) |

`python-dotenv` loads `.env` automatically at runtime.

## Usage

```bash
# Basic usage
python main.py "Implement binary search"

# Also display Claude's specification
python main.py --show-spec "Implement binary search"

# Also display raw generated code before review
python main.py --show-raw "Implement binary search"

# CLI help
python main.py --help
```

## Development Workflows

### Install dependencies
```bash
pip install -r requirements.txt
```

### Adding a new pipeline step
1. Add a method to `ClaudeAgent` or create a new client class in `src/`.
2. Update `Pipeline.run()` in `src/pipeline.py` to call the new step.
3. Add the result field to the `PipelineResult` dataclass.
4. Expose it as an optional CLI flag in `main.py` if needed.

### Changing models
Set `CLAUDE_MODEL` or `CODEX_MODEL` in `.env` — no code changes needed.

### Adding CLI flags
`main.py` uses [Typer](https://typer.tiangolo.com/). Add a new `bool` parameter with `typer.Option(False, "--flag-name")` to the `generate` function.

## Conventions

- **No tests exist yet.** When adding tests, use `pytest` and place files under `tests/`.
- **No CI/CD.** There are no GitHub Actions workflows; run checks locally.
- **System prompts** are defined as module-level constants in `claude_agent.py`, not inline in methods.
- **Model defaults** live in each client class (`DEFAULT_MODEL` pattern); env vars override them.
- **Rich** is used for all terminal output — spinners during API calls, Markdown panels for results.
- **Never commit `.env`** — it is gitignored. Use `.env.example` to document required keys.
- **Python cache** (`__pycache__`, `*.pyc`, `*.pyo`) and virtual environments (`.venv/`, `venv/`) are gitignored.

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `anthropic` | >=0.40.0 | Anthropic Claude API client |
| `openai` | >=1.50.0 | OpenAI Codex API client |
| `python-dotenv` | >=1.0.0 | Load `.env` into environment |
| `typer` | >=0.12.0 | CLI framework |
| `rich` | >=13.0.0 | Terminal formatting (spinners, Markdown, panels) |

## Git Branches

- `claude/add-claude-documentation-I5KbN` — current documentation branch
- `claude/integrate-codex-claude-code-ssgol` — initial integration branch
