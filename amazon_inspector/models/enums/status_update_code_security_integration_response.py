from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateCodeSecurityIntegrationResponse(str, Enum):
    """The current status of the updated code security integration."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DISABLING = "DISABLING"

    __str__ = str.__str__


StatusUpdateCodeSecurityIntegrationResponseOrStr: TypeAlias = Annotated[
    StatusUpdateCodeSecurityIntegrationResponse | str, open_enum_validator(StatusUpdateCodeSecurityIntegrationResponse)
]
