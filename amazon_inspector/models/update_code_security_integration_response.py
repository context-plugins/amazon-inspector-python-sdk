from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_code_security_integration_response import StatusUpdateCodeSecurityIntegrationResponseOrStr


class UpdateCodeSecurityIntegrationResponse(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the updated code security integration."""

    status: StatusUpdateCodeSecurityIntegrationResponseOrStr
    """The current status of the updated code security integration."""


class UpdateCodeSecurityIntegrationResponseDict(TypedDict):
    integration_arn: str
    status: StatusUpdateCodeSecurityIntegrationResponseOrStr
