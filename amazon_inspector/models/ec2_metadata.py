from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2Metadata(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the instance."""

    ami_id: Optional[str] = Field(default=UNSET, alias="amiId")
    """The ID of the Amazon Machine Image (AMI) used to launch the instance."""

    platform: Optional[str] = UNSET
    """The platform of the instance."""


class Ec2MetadataDict(TypedDict):
    tags: NotRequired[dict[str, str]]
    ami_id: NotRequired[str]
    platform: NotRequired[str]
