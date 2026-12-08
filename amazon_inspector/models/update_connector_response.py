from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectorResponse(SdkBaseModel):
    connector_arn: Optional[str] = Field(default=UNSET, alias="connectorArn")
    """The Amazon Resource Name (ARN) of the updated connector."""


class UpdateConnectorResponseDict(TypedDict):
    connector_arn: NotRequired[str]
