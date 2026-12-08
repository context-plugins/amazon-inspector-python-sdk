from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_detail_update import ProviderDetailUpdate, ProviderDetailUpdateDict


class ConnectorUpdateRequest(SdkBaseModel):
    connector_arn: str = Field(alias="connectorArn")
    """The Amazon Resource Name (ARN) of the connector to update."""

    description: Optional[str] = UNSET
    """The updated description of the connector."""

    provider_detail: Optional[ProviderDetailUpdate] = Field(default=UNSET, alias="providerDetail")
    """Exactly one member is set."""


class ConnectorUpdateRequestDict(TypedDict):
    connector_arn: str
    description: NotRequired[str]
    provider_detail: NotRequired[ProviderDetailUpdateDict]
