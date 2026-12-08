from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provider_detail_create import ProviderDetailCreate, ProviderDetailCreateDict


class ConnectorCreateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If this token matches a previous request, the service ignores the request but does not return an error."""

    name: str
    """The name of the connector."""

    provider: Literal["AZURE"] = "AZURE"
    """The cloud provider for the connector."""

    description: Optional[str] = UNSET
    """A description of the connector."""

    provider_detail: ProviderDetailCreate = Field(alias="providerDetail")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the connector."""


class ConnectorCreateRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    provider: Literal["AZURE"]
    description: NotRequired[str]
    provider_detail: ProviderDetailCreateDict
    tags: NotRequired[dict[str, str]]
