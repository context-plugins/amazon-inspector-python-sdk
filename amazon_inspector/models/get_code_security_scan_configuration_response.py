from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_scan_configuration import CodeSecurityScanConfiguration, CodeSecurityScanConfigurationDict
from .enums.level_inspector2_codesecurity_api import LevelInspector2CodesecurityApiOrStr
from .scope_settings import ScopeSettings, ScopeSettingsDict


class GetCodeSecurityScanConfigurationResponse(SdkBaseModel):
    scan_configuration_arn: Optional[str] = Field(default=UNSET, alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration."""

    name: Optional[str] = UNSET
    """The name of the scan configuration."""

    configuration: Optional[CodeSecurityScanConfiguration] = UNSET
    level: Optional[LevelInspector2CodesecurityApiOrStr] = UNSET
    """The security level for the scan configuration."""

    scope_settings: Optional[ScopeSettings] = Field(default=UNSET, alias="scopeSettings")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the scan configuration was created."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp when the scan configuration was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the scan configuration."""


class GetCodeSecurityScanConfigurationResponseDict(TypedDict):
    scan_configuration_arn: NotRequired[str]
    name: NotRequired[str]
    configuration: NotRequired[CodeSecurityScanConfigurationDict]
    level: NotRequired[LevelInspector2CodesecurityApiOrStr]
    scope_settings: NotRequired[ScopeSettingsDict]
    created_at: NotRequired[str]
    last_updated_at: NotRequired[str]
    tags: NotRequired[dict[str, str]]
