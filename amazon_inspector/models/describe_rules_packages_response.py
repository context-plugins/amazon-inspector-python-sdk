from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict
from .rules_package import RulesPackage, RulesPackageDict


class DescribeRulesPackagesResponse(SdkBaseModel):
    rules_packages: list[RulesPackage] = Field(alias="rulesPackages")
    """Information about the rules package."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Rules package details that cannot be described. An error code is provided for each failed item."""


class DescribeRulesPackagesResponseDict(TypedDict):
    rules_packages: list[RulesPackageDict]
    failed_items: dict[str, FailedItemDetailsDict]
