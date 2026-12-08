from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class CodeSecurityScanConfigurationAssociationSummary(SdkBaseModel):
    resource: Optional[CodeSecurityResource] = UNSET
    """Exactly one member is set."""


class CodeSecurityScanConfigurationAssociationSummaryDict(TypedDict):
    resource: NotRequired[CodeSecurityResourceDict]
