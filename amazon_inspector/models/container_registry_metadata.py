from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerRegistryMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the container registry."""


class ContainerRegistryMetadataDict(TypedDict):
    name: NotRequired[str]
