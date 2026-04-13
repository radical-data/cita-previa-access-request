from __future__ import annotations

from pathlib import Path

from cita_previa_access_request.load import load_request_data_file


def test_load_example_toml() -> None:
    path = Path("examples/request.example.toml")

    request = load_request_data_file(path)

    assert request.applicant.full_name == "Example Person"
    assert request.applicant.primary_id_kind == "pasaporte"
    assert request.applicant.primary_id_number == "AB1234567"
    assert str(request.applicant.email) == "sample.person@proton.me"

    assert request.appointment.code == "ABC1234Z"
    assert request.appointment.office == "CNP COMISARÍA LOCAL DE EJEMPLO"

    assert [str(email) for email in request.identifiers_used.emails] == [
        "sample.person@proton.me"
    ]
    assert request.delivery.place == "Madrid"
