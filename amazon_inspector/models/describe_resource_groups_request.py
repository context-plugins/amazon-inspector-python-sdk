from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeResourceGroupsRequest(SdkBaseModel):
    resource_group_arns: list[str] = Field(alias="resourceGroupArns")
    """The ARN that specifies the resource group that you want to describe."""


class DescribeResourceGroupsRequestDict(TypedDict):
    resource_group_arns: list[str]
