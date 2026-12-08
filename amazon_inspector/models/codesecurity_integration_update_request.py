from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .update_integration_details import UpdateIntegrationDetails, UpdateIntegrationDetailsDict


class CodesecurityIntegrationUpdateRequest(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration to update."""

    details: UpdateIntegrationDetails
    """Exactly one member is set."""


class CodesecurityIntegrationUpdateRequestDict(TypedDict):
    integration_arn: str
    details: UpdateIntegrationDetailsDict
