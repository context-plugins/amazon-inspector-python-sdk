from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_status import ResourceStatus, ResourceStatusDict


class FailedAccount(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID."""

    status: Optional[str] = UNSET
    """The status of Amazon Inspector for the account."""

    resource_status: Optional[ResourceStatus] = Field(default=UNSET, alias="resourceStatus")
    error_code: str = Field(alias="errorCode")
    """The error code explaining why the account failed to enable Amazon Inspector."""

    error_message: str = Field(alias="errorMessage")
    """The error message received when the account failed to enable Amazon Inspector."""


class FailedAccountDict(TypedDict):
    account_id: str
    status: NotRequired[str]
    resource_status: NotRequired[ResourceStatusDict]
    error_code: str
    error_message: str
