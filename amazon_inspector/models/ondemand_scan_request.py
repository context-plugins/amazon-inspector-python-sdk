from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OndemandScanRequest(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource to scan on demand."""

    resource_type: Literal["AMI"] = Field(default="AMI", alias="resourceType")
    """The type of the resource to scan on demand."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class OndemandScanRequestDict(TypedDict):
    resource_id: str
    resource_type: Literal["AMI"]
    client_token: NotRequired[str]
