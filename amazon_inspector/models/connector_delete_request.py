from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectorDeleteRequest(SdkBaseModel):
    connector_arn: str = Field(alias="connectorArn")
    """The Amazon Resource Name (ARN) of the connector to delete."""


class ConnectorDeleteRequestDict(TypedDict):
    connector_arn: str
