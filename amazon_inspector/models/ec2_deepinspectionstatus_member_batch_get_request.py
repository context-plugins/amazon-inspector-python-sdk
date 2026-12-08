from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2DeepinspectionstatusMemberBatchGetRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The unique identifiers for the Amazon Web Services accounts to retrieve Amazon Inspector deep inspection
    activation status for."""


class Ec2DeepinspectionstatusMemberBatchGetRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
