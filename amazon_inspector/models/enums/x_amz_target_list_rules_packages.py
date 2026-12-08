from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRulesPackages(str, Enum):
    INSPECTOR_SERVICE_LIST_RULES_PACKAGES = "InspectorService.ListRulesPackages"

    __str__ = str.__str__


XAmzTargetListRulesPackagesOrStr: TypeAlias = Annotated[
    XAmzTargetListRulesPackages | str, open_enum_validator(XAmzTargetListRulesPackages)
]
