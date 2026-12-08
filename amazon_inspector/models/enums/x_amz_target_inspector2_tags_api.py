from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInspector2TagsApi(str, Enum):
    INSPECTOR_SERVICE_LIST_TAGS_FOR_RESOURCE = "InspectorService.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetInspector2TagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetInspector2TagsApi | str, open_enum_validator(XAmzTargetInspector2TagsApi)
]
