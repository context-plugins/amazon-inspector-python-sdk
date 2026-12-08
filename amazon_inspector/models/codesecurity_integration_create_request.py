from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_integration_detail import CreateIntegrationDetail, CreateIntegrationDetailDict
from .enums.type import TypeOrStr


class CodesecurityIntegrationCreateRequest(SdkBaseModel):
    name: str
    """The name of the code security integration."""

    type_: TypeOrStr = Field(alias="type")
    """The type of repository provider for the integration."""

    details: Optional[CreateIntegrationDetail] = UNSET
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the code security integration."""


class CodesecurityIntegrationCreateRequestDict(TypedDict):
    name: str
    type_: TypeOrStr
    details: NotRequired[CreateIntegrationDetailDict]
    tags: NotRequired[dict[str, str]]
