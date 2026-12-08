from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class InspectorScanInternalServerExceptionError(SdkBaseModel):
    message: str
    reason: ReasonOrStr
    """The reason for the validation failure."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds to wait before retrying the request."""


class InspectorScanInternalServerExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonOrStr
    retry_after_seconds: NotRequired[int]
