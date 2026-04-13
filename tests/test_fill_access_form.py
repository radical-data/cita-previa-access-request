from __future__ import annotations

from pathlib import Path

from cita_previa_access_request.fill_access_form import build_access_form_field_values
from cita_previa_access_request.load import load_request_data_file


def test_build_access_form_field_values_uses_defaults_and_request_values() -> None:
    request = load_request_data_file(Path("examples/request.example.toml"))

    values = build_access_form_field_values(request)

    assert values["Nombre / razón social"] == "Dirección General de la Policía"
    assert (
        values["Dirección de la Oficina / Servicio"]
        == "División de Documentación (DIR3 E04948201)"
    )
    assert values["Número"] == "s/n"
    assert values["Código postal"] == "28043"
    assert values["Localidad responsable"] == "Madrid"
    assert values["Provincia responsable"] == "Madrid"
    assert values["Comunidad Autónoma responsable"] == "Comunidad de Madrid"

    assert values["Nombre"] == "Example Person"
    assert values["Domicilio"] == "Calle Falsa"
    assert values["Nº"] == "123"
    assert values["Localidad"] == "Madrid"
    assert values["Provincia"] == "Madrid"
    assert values["C.P"] == "28013"
    assert values["Comunidad Autónoma"] == "Comunidad de Madrid"
    assert values["D.N.I"] == "pasaporte AB1234567"
    assert values["email"] == "sample.person@proton.me"

    assert values["Lugar"] == "Madrid"
    assert values["Día"] == "1"
    assert values["Mes"] == "enero"
    assert values["Año"] == "26"
    assert values["Firmado"] == "Example Person"
