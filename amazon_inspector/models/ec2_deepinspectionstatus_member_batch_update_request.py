from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .member_account_ec2_deep_inspection_status import (
    MemberAccountEc2DeepInspectionStatus,
    MemberAccountEc2DeepInspectionStatusDict,
)


class Ec2DeepinspectionstatusMemberBatchUpdateRequest(SdkBaseModel):
    account_ids: list[MemberAccountEc2DeepInspectionStatus] = Field(alias="accountIds")
    """The unique identifiers for the Amazon Web Services accounts to change Amazon Inspector deep inspection status
    for."""


class Ec2DeepinspectionstatusMemberBatchUpdateRequestDict(TypedDict):
    account_ids: list[MemberAccountEc2DeepInspectionStatusDict]
