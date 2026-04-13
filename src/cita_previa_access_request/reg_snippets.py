from __future__ import annotations

from cita_previa_access_request.models import RequestData

REG_ORGANISMO = "S.G. de Innovación, Calidad e Inspección de los Servicios"


def build_reg_organismo(_: RequestData) -> str:
    return REG_ORGANISMO


def build_reg_asunto(request: RequestData) -> str:
    return (
        "Ejercicio del derecho de acceso (art. 15 RGPD) respecto del tratamiento "
        f"“{request.treatment_name}” de {request.controller.name}"
    )


def build_reg_expone(request: RequestData) -> str:
    parts = [
        (
            "Se adjunta solicitud de ejercicio del derecho de acceso conforme al "
            "artículo 15 del Reglamento (UE) 2016/679, dirigida específicamente "
            f"al tratamiento “{request.treatment_name}” de {request.controller.name}, "
            "cuyo responsable figura en el Inventario de Actividades de Tratamiento "
            f"del Ministerio del Interior como {request.controller.office}."
        )
    ]

    if request.appointment.code:
        parts.append(
            (
                "La solicitud se refiere, en particular, a la cita con número de "
                f"justificante {request.appointment.code}, correspondiente al trámite "
                f"{request.appointment.tramite}, en la oficina "
                f"{request.appointment.office}, con fecha "
                f"{request.appointment.date} a las {request.appointment.time}."
            )
        )

    return "\n\n".join(parts)


def build_reg_solicita(_: RequestData) -> str:
    return (
        "Se solicita la tramitación de la solicitud adjunta y su remisión al "
        "responsable del tratamiento identificado, en caso de que no corresponda "
        "al órgano receptor."
    )


def build_reg_attachments(_: RequestData) -> str:
    return "\n".join(
        [
            "- Formulario de ejercicio del derecho de acceso",
            "- Anexo a la solicitud de ejercicio del derecho de acceso",
        ]
    )


def build_reg_snippets_text(request: RequestData) -> str:
    sections = [
        ("Código y nombre del organismo o entidad", build_reg_organismo(request)),
        ("Asunto", build_reg_asunto(request)),
        ("Expone", build_reg_expone(request)),
        ("Solicita", build_reg_solicita(request)),
        ("Documentos adjuntos previstos", build_reg_attachments(request)),
    ]

    return "\n\n".join(f"[{title}]\n{body}" for title, body in sections)
