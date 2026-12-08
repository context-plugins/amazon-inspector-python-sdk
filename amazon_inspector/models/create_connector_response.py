from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateConnectorResponse(SdkBaseModel):
    connector_arn: str = Field(alias="connectorArn")
    """The Amazon Resource Name (ARN) of the created connector."""


class CreateConnectorResponseDict(TypedDict):
    connector_arn: str
