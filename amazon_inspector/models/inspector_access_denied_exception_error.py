from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class InspectorAccessDeniedExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    error_code: ErrorCodeOrStr = Field(alias="errorCode")
    """Code that indicates the type of error that is generated."""

    can_retry: bool = Field(alias="canRetry")
    """You can immediately retry your request."""


class InspectorAccessDeniedExceptionErrorDict(TypedDict):
    message: str
    error_code: ErrorCodeOrStr
    can_retry: bool
