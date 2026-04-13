# Cita Previa Access Request

Generate the annex PDF for a data access request relating to the "Cita previa" processing activity.

## Current scope

At the moment, the project supports:

- loading request data from TOML
- rendering the annex PDF via Typst
- exposing the same request model for future CLI and API use

## Input format

The input format is TOML.

See:

- `examples/request.example.toml`

## CLI

Render an annex PDF:

```bash
uv run cita-previa-access-request render-annex examples/request.example.toml
```

```bash
uv run cita-previa-access-request render-annex examples/request.example.toml -o /tmp/annex.pdf
```

## Developing

### Common commands

```bash
uv run ruff check --fix .
uv run ruff format .
uv run pyright
uv run pytest
```

Run the API locally:

```bash
uv run uvicorn cita_previa_access_request.api:app --reload
```
