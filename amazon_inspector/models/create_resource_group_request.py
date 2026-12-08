from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_group_tag import ResourceGroupTag, ResourceGroupTagDict


class CreateResourceGroupRequest(SdkBaseModel):
    resource_group_tags: list[ResourceGroupTag] = Field(alias="resourceGroupTags")
    """A collection of keys and an array of possible values,
    '[{"key":"key1","values":["Value1","Value2"]},{"key":"Key2","values":["Value3"]}]'. For
    example,'[{"key":"Name","values":["TestEC2Instance"]}]'."""


class CreateResourceGroupRequestDict(TypedDict):
    resource_group_tags: list[ResourceGroupTagDict]
