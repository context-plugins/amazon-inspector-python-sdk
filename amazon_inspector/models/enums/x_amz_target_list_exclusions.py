from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExclusions(str, Enum):
    INSPECTOR_SERVICE_LIST_EXCLUSIONS = "InspectorService.ListExclusions"

    __str__ = str.__str__


XAmzTargetListExclusionsOrStr: TypeAlias = Annotated[
    XAmzTargetListExclusions | str, open_enum_validator(XAmzTargetListExclusions)
]
