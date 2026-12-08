from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_inspector2_codesecurity_api import StatusInspector2CodesecurityApiOrStr
from .enums.type import TypeOrStr


class GetCodeSecurityIntegrationResponse(SdkBaseModel):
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

    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL used to authorize the integration with the repository provider. This is only returned if reauthorization
    is required to fix a connection issue. Otherwise, it is null."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the code security integration."""


class GetCodeSecurityIntegrationResponseDict(TypedDict):
    integration_arn: str
    name: str
    type_: TypeOrStr
    status: StatusInspector2CodesecurityApiOrStr
    status_reason: str
    created_on: str
    last_update_on: str
    authorization_url: NotRequired[str]
    tags: NotRequired[dict[str, str]]
