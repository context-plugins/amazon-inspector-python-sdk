from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegated_admin import DelegatedAdmin, DelegatedAdminDict


class GetDelegatedAdminAccountResponse(SdkBaseModel):
    delegated_admin: Optional[DelegatedAdmin] = Field(default=UNSET, alias="delegatedAdmin")


class GetDelegatedAdminAccountResponseDict(TypedDict):
    delegated_admin: NotRequired[DelegatedAdminDict]
