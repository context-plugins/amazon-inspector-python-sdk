from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceTemporarilyUnavailableExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    can_retry: bool = Field(alias="canRetry")
    """You can wait and then retry your request."""


class ServiceTemporarilyUnavailableExceptionErrorDict(TypedDict):
    message: str
    can_retry: bool
