from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict
from .inspector_finding import InspectorFinding, InspectorFindingDict


class DescribeFindingsResponse(SdkBaseModel):
    findings: list[InspectorFinding]
    """Information about the finding."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Finding details that cannot be described. An error code is provided for each failed item."""


class DescribeFindingsResponseDict(TypedDict):
    findings: list[InspectorFindingDict]
    failed_items: dict[str, FailedItemDetailsDict]
