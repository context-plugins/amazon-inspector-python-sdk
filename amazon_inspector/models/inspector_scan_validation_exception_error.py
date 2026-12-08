from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_unknownoperation import ReasonUnknownoperationOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class InspectorScanValidationExceptionError(SdkBaseModel):
    message: str
    reason: ReasonUnknownoperationOrStr
    """The reason for the validation failure."""

    fields: Optional[list[ValidationExceptionField]] = UNSET
    """The fields that failed validation."""


class InspectorScanValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonUnknownoperationOrStr
    fields: NotRequired[list[ValidationExceptionFieldDict]]
