from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission import Permission, PermissionDict


class ListAccountPermissionsResponse(SdkBaseModel):
    permissions: list[Permission]
    """Contains details on the permissions an account has to configure Amazon Inspector."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListAccountPermissionsResponseDict(TypedDict):
    permissions: list[PermissionDict]
    next_token: NotRequired[str]
