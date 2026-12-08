from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_status import ResourceStatus, ResourceStatusDict


class Account(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The ID of the Amazon Web Services account."""

    status: str
    """The status of Amazon Inspector for the account."""

    resource_status: ResourceStatus = Field(alias="resourceStatus")


class AccountDict(TypedDict):
    account_id: str
    status: str
    resource_status: ResourceStatusDict
