from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExclusions(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_EXCLUSIONS = "InspectorService.DescribeExclusions"

    __str__ = str.__str__


XAmzTargetDescribeExclusionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExclusions | str, open_enum_validator(XAmzTargetDescribeExclusions)
]
