from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that exceeds a service quota."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
