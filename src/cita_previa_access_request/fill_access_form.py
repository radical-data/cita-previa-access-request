from __future__ import annotations

from importlib.resources import as_file, files
from pathlib import Path
from typing import Final

from pypdf import PdfReader, PdfWriter

from cita_previa_access_request.models import RequestData

PACKAGE_NAME: Final[str] = "cita_previa_access_request"
ASSETS_DIR: Final[str] = "assets"
DEFAULT_TEMPLATE_FILENAME: Final[str] = "formulario-derecho-de-acceso.pdf"


def fill_access_form_pdf(
    request: RequestData,
    output_path: Path,
    template_path: Path | None = None,
) -> Path:
    resolved_template_path = _resolve_template_path(template_path)
    output_path = output_path.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    reader = PdfReader(str(resolved_template_path))
    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    writer.set_need_appearances_writer(True)

    field_values = build_access_form_field_values(request)

    for page in writer.pages:
        writer.update_page_form_field_values(
            page,
            field_values,
            auto_regenerate=False,
        )

    with output_path.open("wb") as file_obj:
        writer.write(file_obj)

    return output_path


def build_access_form_field_values(request: RequestData) -> dict[str, str]:
    applicant_id = (
        f"{request.applicant.primary_id_kind} {request.applicant.primary_id_number}"
    )

    return {
        "Nombre / razón social": request.controller.name,
        "Dirección de la Oficina / Servicio": request.controller.office,
        "Número": request.controller.number,
        "Código postal": request.controller.postal_code,
        "Localidad responsable": request.controller.locality,
        "Provincia responsable": request.controller.province,
        "Comunidad Autónoma responsable": request.controller.autonomous_community,
        "Nombre": request.applicant.full_name,
        "Domicilio": request.applicant.address_street,
        "Nº": request.applicant.address_number,
        "Localidad": request.applicant.locality,
        "Provincia": request.applicant.province,
        "C.P": request.applicant.postal_code,
        "Comunidad Autónoma": request.applicant.autonomous_community,
        "D.N.I": applicant_id,
        "email": str(request.applicant.email),
        "Lugar": request.delivery.place,
        "Día": request.delivery.day_text,
        "Mes": request.delivery.month_text,
        "Año": request.delivery.year_text_two_digits,
        "Firmado": request.applicant.full_name,
    }


def _resolve_template_path(template_path: Path | None) -> Path:
    if template_path is not None:
        resolved = template_path.resolve()
        if not resolved.is_file():
            raise FileNotFoundError(f"Form template not found: {resolved}")
        return resolved

    resource = files(PACKAGE_NAME).joinpath(ASSETS_DIR, DEFAULT_TEMPLATE_FILENAME)
    with as_file(resource) as candidate_path:
        resolved = Path(candidate_path)
        if resolved.is_file():
            return resolved

    raise FileNotFoundError(
        "No default form template was found. Either place "
        f"{DEFAULT_TEMPLATE_FILENAME} in src/cita_previa_access_request/assets/ "
        "or pass --template with the path to the blank AEPD form PDF."
    )
