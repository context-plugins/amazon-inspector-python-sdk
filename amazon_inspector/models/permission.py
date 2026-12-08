from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Permission(SdkBaseModel):
    service: str
    """The services that the permissions allow an account to perform the given operations for."""

    operation: str
    """The operations that can be performed with the given permissions."""


class PermissionDict(TypedDict):
    service: str
    operation: str
