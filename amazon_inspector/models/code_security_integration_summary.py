from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_inspector2_codesecurity_api import StatusInspector2CodesecurityApiOrStr
from .enums.type import TypeOrStr


class CodeSecurityIntegrationSummary(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration."""

    name: str
    """The name of the code security integration."""

    type_: TypeOrStr = Field(alias="type")
    """The type of repository provider for the integration."""

    status: StatusInspector2CodesecurityApiOrStr
    """The current status of the code security integration."""

    status_reason: str = Field(alias="statusReason")
    """The reason for the current status of the code security integration."""

    created_on: str = Field(alias="createdOn")
    """The timestamp when the code security integration was created."""

    last_update_on: str = Field(alias="lastUpdateOn")
    """The timestamp when the code security integration was last updated."""


class CodeSecurityIntegrationSummaryDict(TypedDict):
    integration_arn: str
    name: str
    type_: TypeOrStr
    status: StatusInspector2CodesecurityApiOrStr
    status_reason: str
    created_on: str
    last_update_on: str
