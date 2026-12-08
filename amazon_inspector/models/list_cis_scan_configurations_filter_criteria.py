from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_string_filter import CisStringFilter, CisStringFilterDict
from .tag_filter import TagFilter, TagFilterDict


class ListCisScanConfigurationsFilterCriteria(SdkBaseModel):
    scan_name_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="scanNameFilters")
    """The list of scan name filters."""

    target_resource_tag_filters: Optional[list[TagFilter]] = Field(default=UNSET, alias="targetResourceTagFilters")
    """The list of target resource tag filters."""

    scan_configuration_arn_filters: Optional[list[CisStringFilter]] = Field(
        default=UNSET, alias="scanConfigurationArnFilters"
    )
    """The list of scan configuration ARN filters."""


class ListCisScanConfigurationsFilterCriteriaDict(TypedDict):
    scan_name_filters: NotRequired[list[CisStringFilterDict]]
    target_resource_tag_filters: NotRequired[list[TagFilterDict]]
    scan_configuration_arn_filters: NotRequired[list[CisStringFilterDict]]
