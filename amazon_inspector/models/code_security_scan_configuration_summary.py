from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.continuous_integration_scan_supported_event import ContinuousIntegrationScanSupportedEventOrStr
from .enums.periodic_scan_frequency import PeriodicScanFrequencyOrStr
from .enums.rule_set_category import RuleSetCategoryOrStr
from .scope_settings import ScopeSettings, ScopeSettingsDict


class CodeSecurityScanConfigurationSummary(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration."""

    name: str
    """The name of the scan configuration."""

    owner_account_id: str = Field(alias="ownerAccountId")
    """The Amazon Web Services account ID that owns the scan configuration."""

    periodic_scan_frequency: Optional[PeriodicScanFrequencyOrStr] = Field(default=UNSET, alias="periodicScanFrequency")
    """The frequency at which periodic scans are performed."""

    frequency_expression: Optional[str] = Field(default=UNSET, alias="frequencyExpression")
    """The schedule expression for periodic scans, in cron format."""

    continuous_integration_scan_supported_events: Optional[list[ContinuousIntegrationScanSupportedEventOrStr]] = Field(
        default=UNSET, alias="continuousIntegrationScanSupportedEvents"
    )
    """The repository events that trigger continuous integration scans."""

    rule_set_categories: list[RuleSetCategoryOrStr] = Field(alias="ruleSetCategories")
    """The categories of security rules applied during the scan."""

    scope_settings: Optional[ScopeSettings] = Field(default=UNSET, alias="scopeSettings")


class CodeSecurityScanConfigurationSummaryDict(TypedDict):
    scan_configuration_arn: str
    name: str
    owner_account_id: str
    periodic_scan_frequency: NotRequired[PeriodicScanFrequencyOrStr]
    frequency_expression: NotRequired[str]
    continuous_integration_scan_supported_events: NotRequired[list[ContinuousIntegrationScanSupportedEventOrStr]]
    rule_set_categories: list[RuleSetCategoryOrStr]
    scope_settings: NotRequired[ScopeSettingsDict]
