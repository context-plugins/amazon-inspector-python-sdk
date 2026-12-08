from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_scan_configuration import CodeSecurityScanConfiguration, CodeSecurityScanConfigurationDict
from .enums.level_inspector2_codesecurity_api import LevelInspector2CodesecurityApiOrStr
from .scope_settings import ScopeSettings, ScopeSettingsDict


class CodesecurityScanConfigurationCreateRequest(SdkBaseModel):
    name: str
    """The name of the scan configuration."""

    level: LevelInspector2CodesecurityApiOrStr
    """The security level for the scan configuration."""

    configuration: CodeSecurityScanConfiguration
    scope_settings: Optional[ScopeSettings] = Field(default=UNSET, alias="scopeSettings")
    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the scan configuration."""


class CodesecurityScanConfigurationCreateRequestDict(TypedDict):
    name: str
    level: LevelInspector2CodesecurityApiOrStr
    configuration: CodeSecurityScanConfigurationDict
    scope_settings: NotRequired[ScopeSettingsDict]
    tags: NotRequired[dict[str, str]]
