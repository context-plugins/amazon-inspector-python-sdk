from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exclusion import Exclusion, ExclusionDict
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict


class DescribeExclusionsResponse(SdkBaseModel):
    exclusions: dict[str, Exclusion]
    """Information about the exclusions."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Exclusion details that cannot be described. An error code is provided for each failed item."""


class DescribeExclusionsResponseDict(TypedDict):
    exclusions: dict[str, ExclusionDict]
    failed_items: dict[str, FailedItemDetailsDict]
