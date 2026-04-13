from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Final

from importlib.resources import as_file, files

from cita_previa_access_request.models import RequestData

PACKAGE_NAME: Final[str] = "cita_previa_access_request"
TYPST_DIR: Final[str] = "typst"
TYPST_MAIN: Final[str] = "main.typ"
GENERATED_DATA_FILE: Final[str] = "data.typ"


def render_annex_pdf(request: RequestData, output_path: Path) -> Path:
    output_path = output_path.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(
        prefix="cita-previa-access-request-"
    ) as tmp_dir_str:
        tmp_dir = Path(tmp_dir_str)
        project_dir = _materialise_typst_project(tmp_dir=tmp_dir)
        data_path = project_dir / GENERATED_DATA_FILE
        data_path.write_text(_build_typst_data_file(request), encoding="utf-8")

        main_file = project_dir / TYPST_MAIN

        result = subprocess.run(
            ["typst", "compile", str(main_file), str(output_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            stderr = result.stderr.strip()
            raise RuntimeError(f"Typst compilation failed:\n{stderr}")

    return output_path


def _materialise_typst_project(tmp_dir: Path) -> Path:
    source = files(PACKAGE_NAME).joinpath(TYPST_DIR)
    target = tmp_dir / TYPST_DIR

    with as_file(source) as source_path:
        shutil.copytree(source_path, target)

    return target


def _build_typst_data_file(request: RequestData) -> str:
    items = request.to_typst_user_data()
    lines: list[str] = ["#let user = ("]
    for key, value in items.items():
        lines.append(f"  {key}: {_to_typst_value(value)},")
    lines.append(")")
    lines.append("")
    return "\n".join(lines)


def _to_typst_value(value: str | list[str]) -> str:
    if isinstance(value, str):
        return _typst_string(value)

    return _typst_list(value)


def _typst_list(values: list[str]) -> str:
    if not values:
        return "()"

    inner = "\n".join(f"    {_typst_string(value)}," for value in values)
    return f"(\n{inner}\n  )"


def _typst_string(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{escaped}"'
