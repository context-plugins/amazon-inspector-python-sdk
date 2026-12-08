from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OndemandScanStatusRequest(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource whose on-demand scan status is being requested."""

    scan_id: str = Field(alias="scanId")
    """The unique identifier of the on-demand scan whose status is being requested."""

    resource_type: Literal["AMI"] = Field(default="AMI", alias="resourceType")
    """The type of the resource whose on-demand scan status is being requested."""


class OndemandScanStatusRequestDict(TypedDict):
    resource_id: str
    scan_id: str
    resource_type: Literal["AMI"]
