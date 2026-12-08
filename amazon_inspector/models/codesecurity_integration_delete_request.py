from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodesecurityIntegrationDeleteRequest(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration to delete."""


class CodesecurityIntegrationDeleteRequestDict(TypedDict):
    integration_arn: str
