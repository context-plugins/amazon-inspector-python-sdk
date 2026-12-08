from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict


class AddAttributesToFindingsResponse(SdkBaseModel):
    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Attribute details that cannot be described. An error code is provided for each failed item."""


class AddAttributesToFindingsResponseDict(TypedDict):
    failed_items: dict[str, FailedItemDetailsDict]
