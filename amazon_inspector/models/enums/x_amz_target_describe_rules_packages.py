from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRulesPackages(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_RULES_PACKAGES = "InspectorService.DescribeRulesPackages"

    __str__ = str.__str__


XAmzTargetDescribeRulesPackagesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRulesPackages | str, open_enum_validator(XAmzTargetDescribeRulesPackages)
]
