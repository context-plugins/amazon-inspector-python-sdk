from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VmInstanceMetadata(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the VM instance."""

    platform: Optional[str] = UNSET
    """The platform of the VM instance."""

    inventory_hash: Optional[str] = Field(default=UNSET, alias="inventoryHash")
    """The inventory hash of the VM instance."""

    vm_image_reference: Optional[str] = Field(default=UNSET, alias="vmImageReference")
    """The image reference of the VM instance."""


class VmInstanceMetadataDict(TypedDict):
    tags: NotRequired[dict[str, str]]
    platform: NotRequired[str]
    inventory_hash: NotRequired[str]
    vm_image_reference: NotRequired[str]
