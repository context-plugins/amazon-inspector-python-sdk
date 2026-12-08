from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EncryptionkeyResetRequest(SdkBaseModel):
    scan_type: str = Field(alias="scanType")
    """The scan type the key encrypts."""

    resource_type: str = Field(alias="resourceType")
    """The resource type the key encrypts."""


class EncryptionkeyResetRequestDict(TypedDict):
    scan_type: str
    resource_type: str
