from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_enable import AutoEnable, AutoEnableDict


class DescribeOrganizationConfigurationResponse(SdkBaseModel):
    auto_enable: Optional[AutoEnable] = Field(default=UNSET, alias="autoEnable")
    max_account_limit_reached: Optional[bool] = Field(default=UNSET, alias="maxAccountLimitReached")
    """Represents whether your organization has reached the maximum Amazon Web Services account limit for Amazon
    Inspector."""


class DescribeOrganizationConfigurationResponseDict(TypedDict):
    auto_enable: NotRequired[AutoEnableDict]
    max_account_limit_reached: NotRequired[bool]
