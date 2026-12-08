from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_provider_detail_create import AzureProviderDetailCreate, AzureProviderDetailCreateDict


class ProviderDetailCreate(SdkBaseModel):
    """Exactly one member is set."""

    azure: Optional[AzureProviderDetailCreate] = UNSET


class ProviderDetailCreateDict(TypedDict):
    azure: NotRequired[AzureProviderDetailCreateDict]
