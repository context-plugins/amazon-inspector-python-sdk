from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .continuous_integration_scan_configuration import (
    ContinuousIntegrationScanConfiguration,
    ContinuousIntegrationScanConfigurationDict,
)
from .enums.rule_set_category import RuleSetCategoryOrStr
from .periodic_scan_configuration import PeriodicScanConfiguration, PeriodicScanConfigurationDict


class CodeSecurityScanConfiguration(SdkBaseModel):
    periodic_scan_configuration: Optional[PeriodicScanConfiguration] = Field(
        default=UNSET, alias="periodicScanConfiguration"
    )
    continuous_integration_scan_configuration: Optional[ContinuousIntegrationScanConfiguration] = Field(
        default=UNSET, alias="continuousIntegrationScanConfiguration"
    )
    rule_set_categories: list[RuleSetCategoryOrStr] = Field(alias="ruleSetCategories")
    """The categories of security rules to be applied during the scan."""


class CodeSecurityScanConfigurationDict(TypedDict):
    periodic_scan_configuration: NotRequired[PeriodicScanConfigurationDict]
    continuous_integration_scan_configuration: NotRequired[ContinuousIntegrationScanConfigurationDict]
    rule_set_categories: list[RuleSetCategoryOrStr]
