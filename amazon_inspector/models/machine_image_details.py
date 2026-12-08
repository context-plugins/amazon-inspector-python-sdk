from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MachineImageDetails(SdkBaseModel):
    machine_image_id: str = Field(alias="machineImageId")
    """The machine image ID (e.g., ami-0abcdef1234567890)"""

    name: Optional[str] = UNSET
    """Human-readable image name"""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """Account ID that owns the image"""

    platform: Optional[str] = UNSET
    """OS platform (Linux/Windows)"""

    architecture: Optional[str] = UNSET
    """CPU architecture (x86_64/arm64)"""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """When the image was created"""

    state: Optional[str] = UNSET
    """Image state (available/pending/deregistered)"""

    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    """Whether the image is publicly shared"""

    root_device_type: Optional[str] = Field(default=UNSET, alias="rootDeviceType")
    """Root device type (ebs/instance-store) — AWS-specific"""

    virtualization_type: Optional[str] = Field(default=UNSET, alias="virtualizationType")
    """Virtualization type (hvm/paravirtual) — AWS-specific"""

    source_resource_id: Optional[str] = Field(default=UNSET, alias="sourceResourceId")
    """Source resource the image was created from (nullable)"""


class MachineImageDetailsDict(TypedDict):
    machine_image_id: str
    name: NotRequired[str]
    owner_account_id: NotRequired[str]
    platform: NotRequired[str]
    architecture: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    state: NotRequired[str]
    is_public: NotRequired[bool]
    root_device_type: NotRequired[str]
    virtualization_type: NotRequired[str]
    source_resource_id: NotRequired[str]
