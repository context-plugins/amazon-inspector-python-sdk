from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_provider_detail_update import AzureProviderDetailUpdate, AzureProviderDetailUpdateDict


class ProviderDetailUpdate(SdkBaseModel):
    """Exactly one member is set."""

    azure: Optional[AzureProviderDetailUpdate] = UNSET


class ProviderDetailUpdateDict(TypedDict):
    azure: NotRequired[AzureProviderDetailUpdateDict]
