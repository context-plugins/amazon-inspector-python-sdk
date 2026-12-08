from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    can_retry: bool = Field(alias="canRetry")
    """You can immediately retry your request."""


class InternalExceptionErrorDict(TypedDict):
    message: str
    can_retry: bool
