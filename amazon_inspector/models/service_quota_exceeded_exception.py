from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that exceeds a service quota."""


class ServiceQuotaExceededExceptionDict(TypedDict):
    message: str
    resource_id: str
