from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from cita_previa_access_request.api import app


def _request_payload() -> dict[str, object]:
    return {
        "applicant": {
            "full_name": "Example Person",
            "primary_id_kind": "pasaporte",
            "primary_id_number": "AB1234567",
            "email": "sample.person@proton.me",
            "address_street": "Calle Falsa",
            "address_number": "123",
            "locality": "Madrid",
            "province": "Madrid",
            "postal_code": "28013",
            "autonomous_community": "Comunidad de Madrid",
        },
        "identifiers_used": {
            "ids": ["pasaporte AB1234567", "NIE X0000000-X"],
            "emails": ["sample.person@proton.me"],
            "phones": ["+34000000000"],
        },
        "appointment": {
            "code": "ABC1234Z",
            "tramite": "POLICIA-ASIGNACIÓN DE NIE",
            "date": "01/01/2026",
            "time": "09:30",
            "office": "CNP COMISARÍA LOCAL DE EJEMPLO",
            "address": "Calle de Ejemplo 1, 28001 Madrid",
            "refs": [
                "Justificante ABC1234Z",
                "POLICIA-ASIGNACIÓN DE NIE",
                "Cita 01/01/2026 09:30",
            ],
            "related_offices": [
                "CNP COMISARÍA LOCAL DE EJEMPLO",
                "Calle de Ejemplo 1, 28001 Madrid",
            ],
        },
        "delivery": {
            "place": "Madrid",
            "date": "2026-01-01",
        },
    }


def test_health() -> None:
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_render_annex_success(monkeypatch, tmp_path: Path) -> None:
    def fake_render_annex_pdf(*, request: object, output_path: Path) -> Path:
        output_path.write_bytes(b"%PDF-1.7\n%fake\n")
        return output_path

    monkeypatch.setattr(
        "cita_previa_access_request.api.render_annex_pdf", fake_render_annex_pdf
    )

    client = TestClient(app)
    response = client.post("/render/annex", json=_request_payload())

    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert response.headers["content-disposition"] == 'attachment; filename="annex.pdf"'
    assert response.content.startswith(b"%PDF-1.7")


def test_render_annex_failure(monkeypatch) -> None:
    def fake_render_annex_pdf(*, request: object, output_path: Path) -> Path:
        raise RuntimeError("Typst compilation failed:\nboom")

    monkeypatch.setattr(
        "cita_previa_access_request.api.render_annex_pdf", fake_render_annex_pdf
    )

    client = TestClient(app)
    response = client.post("/render/annex", json=_request_payload())

    assert response.status_code == 500
    assert response.json() == {"detail": "Typst compilation failed:\nboom"}
