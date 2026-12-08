from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope_type import ScopeTypeOrStr
from .enums.state_inspector2_connector_api import StateInspector2ConnectorApiOrStr


class ScopeConfiguration(SdkBaseModel):
    scope_type: ScopeTypeOrStr = Field(alias="scopeType")
    """The type of scope. Valid values are TENANT, which scans all resources in the Azure tenant, and SUBSCRIPTION,
    which scans only the resources in the specified Azure subscriptions."""

    scope_values: Optional[list[str]] = Field(default=UNSET, alias="scopeValues")
    """The list of scope values. For subscription-level scope, these are Azure subscription IDs."""

    state: Optional[StateInspector2ConnectorApiOrStr] = UNSET
    """The current state of the scope configuration."""

    state_reason: Optional[str] = Field(default=UNSET, alias="stateReason")
    """The reason for the current state of the scope configuration."""


class ScopeConfigurationDict(TypedDict):
    scope_type: ScopeTypeOrStr
    scope_values: NotRequired[list[str]]
    state: NotRequired[StateInspector2ConnectorApiOrStr]
    state_reason: NotRequired[str]
