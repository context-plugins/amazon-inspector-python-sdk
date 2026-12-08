from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEncryptionKeyResponse(SdkBaseModel):
    kms_key_id: str = Field(alias="kmsKeyId")
    """A kms key ID."""


class GetEncryptionKeyResponseDict(TypedDict):
    kms_key_id: str
