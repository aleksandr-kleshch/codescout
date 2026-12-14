# codescout
CodeScout is an agentic harness for development. It's mostly intended to serve the use cases for its author but it may grow to something that could be useful for others.. who knows.. %)


### Dependencies

CodeScout uses [uv](https://docs.astral.sh/uv/) for dependency management.

## Main scripts

- run the app
```bash
uv run codescout
```

- run tests
```bash
uv run pytest #tests/unit/test_cli.py
```

- run tests (with coverage)
```bash
uv run pytest --cov=codescout --cov-report=term-missing
```

- formatting
```bash
uv run ruff format .
```

- linting
```bash
uv run ruff check .
```

- fix linting issues
```bash
uv run ruff check . --fix
```

- static type checking
```bash
uv run mypy src
```

Add a runtime dependency:

```bash
uv add dependency
```

development dependency:
```bash
uv add --dev dependency
```


