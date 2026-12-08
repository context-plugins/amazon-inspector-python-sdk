from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetExclusionsPreview(str, Enum):
    INSPECTOR_SERVICE_GET_EXCLUSIONS_PREVIEW = "InspectorService.GetExclusionsPreview"

    __str__ = str.__str__


XAmzTargetGetExclusionsPreviewOrStr: TypeAlias = Annotated[
    XAmzTargetGetExclusionsPreview | str, open_enum_validator(XAmzTargetGetExclusionsPreview)
]
