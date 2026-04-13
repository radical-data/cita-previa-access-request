from __future__ import annotations

from pathlib import Path

from cita_previa_access_request.load import load_request_data_file
from cita_previa_access_request.reg_snippets import build_reg_snippets_text


def test_build_reg_snippets_text_contains_expected_sections() -> None:
    request = load_request_data_file(Path("examples/request.example.toml"))

    text = build_reg_snippets_text(request)

    assert "[Código y nombre del organismo o entidad]" in text
    assert "S.G. de Innovación, Calidad e Inspección de los Servicios" in text

    assert "[Asunto]" in text
    assert (
        "Ejercicio del derecho de acceso (art. 15 RGPD) respecto del tratamiento "
        "“Cita previa” de Dirección General de la Policía"
    ) in text

    assert "[Expone]" in text
    assert "Se adjunta solicitud de ejercicio del derecho de acceso" in text
    assert "ABC1234Z" in text
    assert "POLICIA-ASIGNACIÓN DE NIE" in text
    assert "CNP COMISARÍA LOCAL DE EJEMPLO" in text
    assert "01/01/2026 a las 09:30" in text

    assert "[Solicita]" in text
    assert "Se solicita la tramitación de la solicitud adjunta" in text

    assert "[Documentos adjuntos previstos]" in text
    assert "- Formulario de ejercicio del derecho de acceso" in text
    assert "- Anexo a la solicitud de ejercicio del derecho de acceso" in text
