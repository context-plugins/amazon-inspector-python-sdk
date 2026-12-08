from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EncryptionkeyUpdateRequest(SdkBaseModel):
    kms_key_id: str = Field(alias="kmsKeyId")
    """A KMS key ID for the encryption key."""

    scan_type: str = Field(alias="scanType")
    """The scan type for the encryption key."""

    resource_type: str = Field(alias="resourceType")
    """The resource type for the encryption key."""


class EncryptionkeyUpdateRequestDict(TypedDict):
    kms_key_id: str
    scan_type: str
    resource_type: str
