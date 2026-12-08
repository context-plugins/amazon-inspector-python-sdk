from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterCrossAccountAccessRole(str, Enum):
    INSPECTOR_SERVICE_REGISTER_CROSS_ACCOUNT_ACCESS_ROLE = "InspectorService.RegisterCrossAccountAccessRole"

    __str__ = str.__str__


XAmzTargetRegisterCrossAccountAccessRoleOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterCrossAccountAccessRole | str, open_enum_validator(XAmzTargetRegisterCrossAccountAccessRole)
]
