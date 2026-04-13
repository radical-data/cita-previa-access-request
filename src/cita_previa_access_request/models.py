from __future__ import annotations

import re
from typing import Final
from typing import Self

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


class Applicant(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str = Field(min_length=1)
    primary_id_kind: str = Field(min_length=1)
    primary_id_number: str = Field(min_length=1)
    email: EmailStr

    @field_validator(
        "full_name", "primary_id_kind", "primary_id_number", "email", mode="before"
    )
    @classmethod
    def _strip_required_strings(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value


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
    date: str = Field(min_length=1)

    @field_validator("place", "date", mode="before")
    @classmethod
    def _strip_required_strings(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value


class RequestData(BaseModel):
    model_config = ConfigDict(extra="forbid")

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

    def to_typst_user_data(self) -> dict[str, str | list[str]]:
        return {
            "full-name": self.applicant.full_name,
            "primary-id-kind": self.applicant.primary_id_kind,
            "primary-id-number": self.applicant.primary_id_number,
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
            "date": self.delivery.date,
        }
