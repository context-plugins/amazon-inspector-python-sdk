from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeType(str, Enum):
    """The type of scope. Valid values are TENANT, which scans all resources in the Azure tenant, and SUBSCRIPTION,
    which scans only the resources in the specified Azure subscriptions."""

    TENANT = "TENANT"
    SUBSCRIPTION = "SUBSCRIPTION"

    __str__ = str.__str__


ScopeTypeOrStr: TypeAlias = Annotated[ScopeType | str, open_enum_validator(ScopeType)]
