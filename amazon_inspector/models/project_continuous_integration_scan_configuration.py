from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_set_category import RuleSetCategoryOrStr
from .enums.supported_event_inspector2_coverage_api import SupportedEventInspector2CoverageApiOrStr


class ProjectContinuousIntegrationScanConfiguration(SdkBaseModel):
    supported_event: Optional[SupportedEventInspector2CoverageApiOrStr] = Field(default=UNSET, alias="supportedEvent")
    """The repository event that triggers continuous integration scans for the project."""

    rule_set_categories: Optional[list[RuleSetCategoryOrStr]] = Field(default=UNSET, alias="ruleSetCategories")
    """The categories of security rules applied during continuous integration scans for the project."""


class ProjectContinuousIntegrationScanConfigurationDict(TypedDict):
    supported_event: NotRequired[SupportedEventInspector2CoverageApiOrStr]
    rule_set_categories: NotRequired[list[RuleSetCategoryOrStr]]
