from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcrRepositoryMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Amazon ECR repository."""

    scan_frequency: Optional[str] = Field(default=UNSET, alias="scanFrequency")
    """The frequency of scans."""


class EcrRepositoryMetadataDict(TypedDict):
    name: NotRequired[str]
    scan_frequency: NotRequired[str]
