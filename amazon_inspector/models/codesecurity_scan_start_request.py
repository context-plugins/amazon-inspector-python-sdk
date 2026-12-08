from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class CodesecurityScanStartRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    resource: CodeSecurityResource
    """Exactly one member is set."""


class CodesecurityScanStartRequestDict(TypedDict):
    client_token: NotRequired[str]
    resource: CodeSecurityResourceDict
