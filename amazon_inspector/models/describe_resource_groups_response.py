from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict
from .resource_group import ResourceGroup, ResourceGroupDict


class DescribeResourceGroupsResponse(SdkBaseModel):
    resource_groups: list[ResourceGroup] = Field(alias="resourceGroups")
    """Information about a resource group."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Resource group details that cannot be described. An error code is provided for each failed item."""


class DescribeResourceGroupsResponseDict(TypedDict):
    resource_groups: list[ResourceGroupDict]
    failed_items: dict[str, FailedItemDetailsDict]
