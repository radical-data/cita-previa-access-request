from __future__ import annotations

from datetime import date

import pytest
from pydantic import ValidationError

from cita_previa_access_request.models import RequestData


def _base_payload() -> dict[str, object]:
    return {
        "applicant": {
            "full_name": "  Example Person  ",
            "primary_id_kind": " pasaporte ",
            "primary_id_number": " AB1234567 ",
            "email": " sample.person@proton.me ",
            "address_street": " Calle Falsa ",
            "address_number": " 123 ",
            "locality": " Madrid ",
            "province": " Madrid ",
            "postal_code": " 28013 ",
            "autonomous_community": " Comunidad de Madrid ",
        },
        "identifiers_used": {
            "ids": [" pasaporte AB1234567 ", " NIE X0000000-X "],
            "emails": [],
            "phones": [" +34000000000 "],
        },
        "appointment": {
            "code": " ABC1234Z ",
            "tramite": " POLICIA-ASIGNACIÓN DE NIE ",
            "date": "01/01/2026",
            "time": "09:30",
            "office": " CNP COMISARÍA LOCAL DE EJEMPLO ",
            "address": " Calle de Ejemplo 1, 28001 Madrid ",
            "refs": [" Justificante ABC1234Z "],
            "related_offices": [" CNP COMISARÍA LOCAL DE EJEMPLO "],
        },
        "delivery": {
            "place": " Madrid ",
            "date": date(2026, 1, 1),
        },
    }


def test_primary_email_is_inserted_and_strings_are_trimmed() -> None:
    request = RequestData.model_validate(_base_payload())

    assert request.applicant.full_name == "Example Person"
    assert request.applicant.primary_id_kind == "pasaporte"
    assert request.applicant.primary_id_number == "AB1234567"
    assert str(request.applicant.email) == "sample.person@proton.me"
    assert [str(email) for email in request.identifiers_used.emails] == [
        "sample.person@proton.me"
    ]
    assert request.identifiers_used.ids == ["pasaporte AB1234567", "NIE X0000000-X"]
    assert request.identifiers_used.phones == ["+34000000000"]
    assert request.appointment.office == "CNP COMISARÍA LOCAL DE EJEMPLO"
    assert request.applicant.address_street == "Calle Falsa"
    assert request.applicant.address_number == "123"
    assert request.applicant.locality == "Madrid"
    assert request.applicant.province == "Madrid"
    assert request.applicant.postal_code == "28013"
    assert request.applicant.autonomous_community == "Comunidad de Madrid"
    assert request.delivery.place == "Madrid"
    assert request.delivery.date == date(2026, 1, 1)
    assert request.delivery.date_text == "1 de enero de 2026"


def test_delivery_date_defaults_to_current_local_date(monkeypatch) -> None:
    monkeypatch.setattr(
        "cita_previa_access_request.models.current_local_date",
        lambda: date(2026, 4, 13),
    )

    payload = _base_payload()
    delivery = payload["delivery"]
    assert isinstance(delivery, dict)
    delivery.pop("date")

    request = RequestData.model_validate(payload)

    assert request.delivery.date == date(2026, 4, 13)
    assert request.delivery.date_text == "13 de abril de 2026"


@pytest.mark.parametrize(
    ("field_name", "value"),
    [
        ("date", "2026-01-01"),
        ("date", "1/1/2026"),
        ("time", "9:30"),
        ("time", "09.30"),
    ],
)
def test_appointment_date_and_time_formats_are_checked(
    field_name: str, value: str
) -> None:
    payload = _base_payload()
    appointment = payload["appointment"]
    assert isinstance(appointment, dict)
    appointment[field_name] = value

    with pytest.raises(ValidationError):
        RequestData.model_validate(payload)
