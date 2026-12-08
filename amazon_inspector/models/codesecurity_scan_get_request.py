from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class CodesecurityScanGetRequest(SdkBaseModel):
    resource: CodeSecurityResource
    """Exactly one member is set."""

    scan_id: str = Field(alias="scanId")
    """The unique identifier of the scan to retrieve."""


class CodesecurityScanGetRequestDict(TypedDict):
    resource: CodeSecurityResourceDict
    scan_id: str
