from __future__ import annotations

from datetime import date
from pathlib import Path

from cita_previa_access_request.load import load_request_data_file


def test_load_example_toml() -> None:
    path = Path("examples/request.example.toml")

    request = load_request_data_file(path)

    assert request.controller.name == "Dirección General de la Policía"
    assert request.controller.office == "División de Documentación (DIR3 E04948201)"
    assert request.applicant.full_name == "Example Person"
    assert request.applicant.primary_id_kind == "pasaporte"
    assert request.applicant.primary_id_number == "AB1234567"
    assert str(request.applicant.email) == "sample.person@proton.me"
    assert request.applicant.address_street == "Calle Falsa"
    assert request.applicant.address_number == "123"
    assert request.applicant.locality == "Madrid"
    assert request.applicant.province == "Madrid"
    assert request.applicant.postal_code == "28013"
    assert request.applicant.autonomous_community == "Comunidad de Madrid"

    assert request.appointment.code == "ABC1234Z"
    assert request.appointment.office == "CNP COMISARÍA LOCAL DE EJEMPLO"

    assert [str(email) for email in request.identifiers_used.emails] == [
        "sample.person@proton.me"
    ]
    assert request.delivery.place == "Madrid"
    assert request.delivery.date == date(2026, 1, 1)
    assert request.delivery.date_text == "1 de enero de 2026"
