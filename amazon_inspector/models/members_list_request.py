from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MembersListRequest(SdkBaseModel):
    only_associated: Optional[bool] = Field(default=UNSET, alias="onlyAssociated")
    """Specifies whether to list only currently associated members if True or to list all members within the
    organization if False."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results the response can return. If your request would return more than the maximum the
    response will return a nextToken value, use this value when you call the action again to get the remaining
    results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. If your response returns more than the maxResults maximum value it will also
    return a nextToken value. For subsequent calls, use the nextToken value returned from the previous request to
    continue listing results after the first page."""


class MembersListRequestDict(TypedDict):
    only_associated: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
