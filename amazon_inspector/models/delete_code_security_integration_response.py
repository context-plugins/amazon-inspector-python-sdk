from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCodeSecurityIntegrationResponse(SdkBaseModel):
    integration_arn: Optional[str] = Field(default=UNSET, alias="integrationArn")
    """The Amazon Resource Name (ARN) of the deleted code security integration."""


class DeleteCodeSecurityIntegrationResponseDict(TypedDict):
    integration_arn: NotRequired[str]
