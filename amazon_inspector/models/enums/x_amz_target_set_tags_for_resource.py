from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetTagsForResource(str, Enum):
    INSPECTOR_SERVICE_SET_TAGS_FOR_RESOURCE = "InspectorService.SetTagsForResource"

    __str__ = str.__str__


XAmzTargetSetTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetSetTagsForResource | str, open_enum_validator(XAmzTargetSetTagsForResource)
]
