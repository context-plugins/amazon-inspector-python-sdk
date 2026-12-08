from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .auto_enable import AutoEnable, AutoEnableDict


class UpdateOrganizationConfigurationResponse(SdkBaseModel):
    auto_enable: AutoEnable = Field(alias="autoEnable")


class UpdateOrganizationConfigurationResponseDict(TypedDict):
    auto_enable: AutoEnableDict
