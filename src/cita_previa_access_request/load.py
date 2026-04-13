from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any

from cita_previa_access_request.models import RequestData


def load_request_data_file(path: Path) -> RequestData:
    raw = _load_structured_file(path)
    return RequestData.model_validate(raw)


def _load_structured_file(path: Path) -> dict[str, Any]:
    suffix = path.suffix.lower()

    if suffix == ".toml":
        with path.open("rb") as file_obj:
            data = tomllib.load(file_obj)
        if not isinstance(data, dict):
            raise ValueError("TOML root must be a table/object.")
        return data

    raise ValueError(f"Unsupported input format: {path.suffix}. Expected: .toml")
