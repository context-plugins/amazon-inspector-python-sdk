from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerRepositoryMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the container repository."""

    scan_frequency: Optional[str] = Field(default=UNSET, alias="scanFrequency")
    """The scan frequency for the container repository."""


class ContainerRepositoryMetadataDict(TypedDict):
    name: NotRequired[str]
    scan_frequency: NotRequired[str]
