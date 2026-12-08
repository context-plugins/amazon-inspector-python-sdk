from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodesecurityIntegrationGetRequest(SdkBaseModel):
    integration_arn: str = Field(alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration to retrieve."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the code security integration."""


class CodesecurityIntegrationGetRequestDict(TypedDict):
    integration_arn: str
    tags: NotRequired[dict[str, str]]
