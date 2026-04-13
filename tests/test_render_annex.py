from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from cita_previa_access_request.load import load_request_data_file
from cita_previa_access_request.render_annex import (
    _build_typst_data_file,
    render_annex_pdf,
)


def test_build_typst_data_file_contains_expected_fields() -> None:
    request = load_request_data_file(Path("examples/request.example.toml"))

    content = _build_typst_data_file(request)

    assert "#let user = (" in content
    assert (
        'title: "ANEXO A LA SOLICITUD DE EJERCICIO DEL DERECHO DE ACCESO (ART. 15 RGPD)"'
        in content
    )
    assert 'controller-name: "Dirección General de la Policía"' in content
    assert 'treatment-name: "Cita previa"' in content
    assert 'full-name: "Example Person"' in content
    assert 'primary-id-kind: "pasaporte"' in content
    assert 'appointment-code: "ABC1234Z"' in content
    assert 'date: "1 de enero de 2026"' in content


def test_render_annex_pdf_raises_runtime_error_on_typst_failure(
    monkeypatch, tmp_path: Path
) -> None:
    request = load_request_data_file(Path("examples/request.example.toml"))
    output_path = tmp_path / "annex.pdf"

    def fake_run(
        cmd: list[str],
        *,
        capture_output: bool,
        text: bool,
        check: bool,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(
            args=cmd,
            returncode=1,
            stdout="",
            stderr="simulated typst failure",
        )

    monkeypatch.setattr(
        "cita_previa_access_request.render_annex.subprocess.run", fake_run
    )

    with pytest.raises(
        RuntimeError, match="Typst compilation failed:\nsimulated typst failure"
    ):
        render_annex_pdf(request=request, output_path=output_path)
