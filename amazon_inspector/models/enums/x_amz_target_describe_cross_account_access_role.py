from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCrossAccountAccessRole(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_CROSS_ACCOUNT_ACCESS_ROLE = "InspectorService.DescribeCrossAccountAccessRole"

    __str__ = str.__str__


XAmzTargetDescribeCrossAccountAccessRoleOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCrossAccountAccessRole | str, open_enum_validator(XAmzTargetDescribeCrossAccountAccessRole)
]
