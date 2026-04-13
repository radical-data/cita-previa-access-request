from __future__ import annotations

from datetime import date as Date, datetime
import re
from typing import Final
from typing import Self
from zoneinfo import ZoneInfo

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)

DATE_RE: Final[re.Pattern[str]] = re.compile(r"^\d{2}/\d{2}/\d{4}$")
TIME_RE: Final[re.Pattern[str]] = re.compile(r"^\d{2}:\d{2}$")
DEFAULT_CONTROLLER_NAME: Final[str] = "Dirección General de la Policía"
DEFAULT_DOCUMENT_TITLE: Final[str] = (
    "ANEXO A LA SOLICITUD DE EJERCICIO DEL DERECHO DE ACCESO (ART. 15 RGPD)"
)
DEFAULT_DOCUMENT_SUBTITLE: Final[str] = (
    "Tratamiento «Cita previa» de la Dirección General de la Policía"
)
DEFAULT_DOCUMENT_PDF_TITLE: Final[str] = (
    "Anexo a la solicitud de ejercicio del derecho de acceso (art. 15 RGPD)"
)
DEFAULT_CONTROLLER_OFFICE: Final[str] = "División de Documentación (DIR3 E04948201)"
DEFAULT_CONTROLLER_STREET: Final[str] = "c/ Julián González Segador"
DEFAULT_CONTROLLER_NUMBER: Final[str] = "s/n"
DEFAULT_CONTROLLER_POSTAL_CODE: Final[str] = "28043"
DEFAULT_CONTROLLER_LOCALITY: Final[str] = "Madrid"
DEFAULT_CONTROLLER_PROVINCE: Final[str] = "Madrid"
DEFAULT_CONTROLLER_AUTONOMOUS_COMMUNITY: Final[str] = "Comunidad de Madrid"
DEFAULT_TREATMENT_NAME: Final[str] = "Cita previa"
DEFAULT_RELATED_PROCEDURES: Final[tuple[str, ...]] = (
    "cita previa de extranjería",
    "asignación de NIE",
)

EUROPE_LONDON: Final[ZoneInfo] = ZoneInfo("Europe/London")
SPANISH_MONTH_NAMES: Final[dict[int, str]] = {
    1: "enero",
    2: "febrero",
    3: "marzo",
    4: "abril",
    5: "mayo",
    6: "junio",
    7: "julio",
    8: "agosto",
    9: "septiembre",
    10: "octubre",
    11: "noviembre",
    12: "diciembre",
}


def _strip_or_none(value: str | None) -> str | None:
    if value is None:
        return None
    stripped = value.strip()
    return stripped or None


def _strip_list(values: list[str]) -> list[str]:
    cleaned: list[str] = []
    for value in values:
        stripped = value.strip()
        if stripped:
            cleaned.append(stripped)
    return cleaned


def _strip_string(value: object) -> object:
    if isinstance(value, str):
        return value.strip()
    return value


def current_local_date() -> Date:
    return datetime.now(EUROPE_LONDON).date()


class Applicant(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str = Field(min_length=1)
    primary_id_kind: str = Field(min_length=1)
    primary_id_number: str = Field(min_length=1)
    email: EmailStr
    address_street: str = Field(min_length=1)
    address_number: str = ""
    locality: str = Field(min_length=1)
    province: str = Field(min_length=1)
    postal_code: str = Field(min_length=1)
    autonomous_community: str = Field(min_length=1)

    @field_validator("full_name", "primary_id_kind", "primary_id_number", mode="before")
    @classmethod
    def _strip_required_strings(cls, value: object) -> object:
        return _strip_string(value)

    @field_validator(
        "email",
        "address_street",
        "address_number",
        "locality",
        "province",
        "postal_code",
        "autonomous_community",
        mode="before",
    )
    @classmethod
    def _strip_other_strings(cls, value: object) -> object:
        return _strip_string(value)


class IdentifiersUsed(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ids: list[str] = Field(default_factory=list)
    emails: list[EmailStr] = Field(default_factory=list)
    phones: list[str] = Field(default_factory=list)

    @field_validator("ids", "phones", mode="after")
    @classmethod
    def _strip_string_lists(cls, values: list[str]) -> list[str]:
        return _strip_list(values)

    @field_validator("emails", mode="before")
    @classmethod
    def _strip_email_list(cls, values: object) -> object:
        if isinstance(values, list):
            return [
                value.strip() if isinstance(value, str) else value for value in values
            ]
        return values


class Controller(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = DEFAULT_CONTROLLER_NAME
    office: str = DEFAULT_CONTROLLER_OFFICE
    street: str = DEFAULT_CONTROLLER_STREET
    number: str = DEFAULT_CONTROLLER_NUMBER
    postal_code: str = DEFAULT_CONTROLLER_POSTAL_CODE
    locality: str = DEFAULT_CONTROLLER_LOCALITY
    province: str = DEFAULT_CONTROLLER_PROVINCE
    autonomous_community: str = DEFAULT_CONTROLLER_AUTONOMOUS_COMMUNITY

    @field_validator(
        "name",
        "office",
        "street",
        "number",
        "postal_code",
        "locality",
        "province",
        "autonomous_community",
        mode="before",
    )
    @classmethod
    def _strip_strings(cls, value: object) -> object:
        return _strip_string(value)

    def postal_address_text(self) -> str:
        first_line_parts = [self.street]
        if self.number:
            first_line_parts.append(self.number)
        first_line = " ".join(part for part in first_line_parts if part)
        second_line_parts = [self.postal_code, self.locality]
        second_line = " ".join(part for part in second_line_parts if part)
        if first_line and second_line:
            return f"{first_line}, {second_line}"
        return first_line or second_line


class Appointment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str = Field(min_length=1)
    tramite: str = Field(min_length=1)
    date: str = Field(min_length=1)
    time: str = Field(min_length=1)
    office: str = Field(min_length=1)
    address: str | None = None
    refs: list[str] = Field(default_factory=list)
    related_offices: list[str] = Field(default_factory=list)

    @field_validator("code", "tramite", "date", "time", "office", mode="before")
    @classmethod
    def _strip_required_strings(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("address", mode="before")
    @classmethod
    def _strip_optional_string(cls, value: object) -> object:
        if isinstance(value, str):
            return _strip_or_none(value)
        return value

    @field_validator("refs", "related_offices", mode="after")
    @classmethod
    def _strip_string_lists(cls, values: list[str]) -> list[str]:
        return _strip_list(values)

    @field_validator("date")
    @classmethod
    def _validate_date_format(cls, value: str) -> str:
        if not DATE_RE.match(value):
            raise ValueError("date must be in DD/MM/YYYY format")
        return value

    @field_validator("time")
    @classmethod
    def _validate_time_format(cls, value: str) -> str:
        if not TIME_RE.match(value):
            raise ValueError("time must be in HH:MM format")
        return value


class Delivery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    place: str = Field(min_length=1)
    date: Date | None = None

    @field_validator("place", mode="before")
    @classmethod
    def _strip_required_strings(cls, value: object) -> object:
        return _strip_string(value)

    @model_validator(mode="after")
    def ensure_date(self) -> Self:
        if self.date is None:
            self.date = current_local_date()
        return self

    @property
    def day_text(self) -> str:
        assert self.date is not None
        return str(self.date.day)

    @property
    def month_text(self) -> str:
        assert self.date is not None
        return SPANISH_MONTH_NAMES[self.date.month]

    @property
    def year_text(self) -> str:
        assert self.date is not None
        return str(self.date.year)

    @property
    def year_text_two_digits(self) -> str:
        assert self.date is not None
        return f"{self.date.year % 100:02d}"

    @property
    def date_text(self) -> str:
        return f"{self.day_text} de {self.month_text} de {self.year_text}"


class RequestData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    controller: Controller = Field(default_factory=Controller)
    applicant: Applicant
    identifiers_used: IdentifiersUsed = Field(default_factory=IdentifiersUsed)
    appointment: Appointment
    delivery: Delivery

    @model_validator(mode="after")
    def ensure_primary_email_present(self) -> Self:
        email = self.applicant.email
        if email not in self.identifiers_used.emails:
            self.identifiers_used.emails.insert(0, email)
        return self

    @property
    def treatment_name(self) -> str:
        return DEFAULT_TREATMENT_NAME

    def to_typst_user_data(self) -> dict[str, str | list[str]]:
        return {
            "title": DEFAULT_DOCUMENT_TITLE,
            "subtitle": DEFAULT_DOCUMENT_SUBTITLE,
            "pdf-title": DEFAULT_DOCUMENT_PDF_TITLE,
            "full-name": self.applicant.full_name,
            "primary-id-kind": self.applicant.primary_id_kind,
            "primary-id-number": self.applicant.primary_id_number,
            "controller-name": self.controller.name,
            "controller-office": self.controller.office,
            "controller-address": self.controller.postal_address_text(),
            "treatment-name": DEFAULT_TREATMENT_NAME,
            "related-procedures": list(DEFAULT_RELATED_PROCEDURES),
            "email": str(self.applicant.email),
            "emails-used": [str(email) for email in self.identifiers_used.emails],
            "phones-used": self.identifiers_used.phones,
            "ids-used": self.identifiers_used.ids,
            "appointment-code": self.appointment.code,
            "appointment-tramite": self.appointment.tramite,
            "appointment-date": self.appointment.date,
            "appointment-time": self.appointment.time,
            "appointment-office": self.appointment.office,
            "appointment-address": self.appointment.address or "",
            "appointment-refs": self.appointment.refs,
            "related-offices": self.appointment.related_offices,
            "place": self.delivery.place,
            "date": self.delivery.date_text,
        }
