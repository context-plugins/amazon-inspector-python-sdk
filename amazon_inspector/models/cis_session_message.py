from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_inspector2_cissession_api import StatusInspector2CissessionApiOrStr


class CisSessionMessage(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The rule ID for the CIS session message."""

    status: StatusInspector2CissessionApiOrStr
    """The status of the CIS session message."""

    cis_rule_details: str = Field(alias="cisRuleDetails")
    """The CIS rule details for the CIS session message."""


class CisSessionMessageDict(TypedDict):
    rule_id: str
    status: StatusInspector2CissessionApiOrStr
    cis_rule_details: str
