from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_details import ResourceDetails, ResourceDetailsDict


class Resource(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of resource."""

    id: str
    """The ID of the resource."""

    partition: Optional[str] = UNSET
    """The partition of the resource."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region the impacted resource is located in."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the resource."""

    details: Optional[ResourceDetails] = UNSET
    provider: Optional[str] = UNSET
    """The cloud provider of the resource."""

    provider_account_id: Optional[str] = Field(default=UNSET, alias="providerAccountId")
    """The cloud provider account ID of the resource."""

    provider_org_id: Optional[str] = Field(default=UNSET, alias="providerOrgId")
    """The cloud provider organization ID of the resource."""


class ResourceDict(TypedDict):
    type_: str
    id: str
    partition: NotRequired[str]
    region: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    details: NotRequired[ResourceDetailsDict]
    provider: NotRequired[str]
    provider_account_id: NotRequired[str]
    provider_org_id: NotRequired[str]
