from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeResourceGroups(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_RESOURCE_GROUPS = "InspectorService.DescribeResourceGroups"

    __str__ = str.__str__


XAmzTargetDescribeResourceGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeResourceGroups | str, open_enum_validator(XAmzTargetDescribeResourceGroups)
]
