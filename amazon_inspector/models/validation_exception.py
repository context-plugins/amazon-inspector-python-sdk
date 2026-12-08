from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationException(SdkBaseModel):
    message: str
    reason: str
    """The reason for the validation failure."""

    fields: Optional[list[ValidationExceptionField]] = UNSET
    """The fields that failed validation."""


class ValidationExceptionDict(TypedDict):
    message: str
    reason: str
    fields: NotRequired[list[ValidationExceptionFieldDict]]
