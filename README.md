# Cita Previa Access Request

Generate documents for filing a data access request relating to the tratamiento «Cita previa».

## Current scope

At the moment, the project supports:

- loading request data from TOML
- printing copy-paste REG portal snippets
- rendering the annex PDF via Typst
- filling the official AEPD access form PDF
- exposing the same request model for future CLI and API use

## Input format

The input format is TOML.

Use:

- `examples/request.example.toml`

for the sanitised example template.

Put your own real TOML files in:

- `requests/`

That directory is intended for user-specific request files and `requests/*.toml` is gitignored.

Print copy-paste REG portal snippets:

```bash
uv run cita-previa-access-request print-reg-snippets requests/your-request.toml
```

Generate everything at once:

```bash
uv run cita-previa-access-request build-all requests/your-request.toml
```

This creates an output directory next to the input TOML containing annex.pdf, access-form.pdf, and reg-snippets.txt.

## CLI

Render an annex PDF:

```bash
uv run cita-previa-access-request render-annex requests/your-request.toml
```

Fill the official AEPD form:

```bash
uv run cita-previa-access-request fill-access-form requests/your-request.toml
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
