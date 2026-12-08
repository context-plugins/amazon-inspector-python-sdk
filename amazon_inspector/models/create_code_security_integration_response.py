from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_inspector2_codesecurity_api import StatusInspector2CodesecurityApiOrStr


class CreateCodeSecurityIntegrationResponse(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the created code security integration."""

    status: StatusInspector2CodesecurityApiOrStr
    """The current status of the code security integration."""

    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL used to authorize the integration with the repository provider."""


class CreateCodeSecurityIntegrationResponseDict(TypedDict):
    integration_arn: str
    status: StatusInspector2CodesecurityApiOrStr
    authorization_url: NotRequired[str]
