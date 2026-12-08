from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MemberAccountEc2DeepInspectionStatus(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique identifier for the Amazon Web Services account of the organization member."""

    activate_deep_inspection: bool = Field(alias="activateDeepInspection")
    """Whether Amazon Inspector deep inspection is active in the account. If TRUE Amazon Inspector deep inspection is
    active, if FALSE it is not active."""


class MemberAccountEc2DeepInspectionStatusDict(TypedDict):
    account_id: str
    activate_deep_inspection: bool
