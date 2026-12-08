from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .resource_group_tag import ResourceGroupTag, ResourceGroupTagDict


class ResourceGroup(SdkBaseModel):
    arn: str
    """The ARN of the resource group."""

    tags: list[ResourceGroupTag]
    """The tags (key and value pairs) of the resource group. This data type property is used in the CreateResourceGroup
    action."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which resource group is created."""


class ResourceGroupDict(TypedDict):
    arn: str
    tags: list[ResourceGroupTagDict]
    created_at: RFC3339DateTime
