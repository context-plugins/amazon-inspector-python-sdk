from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateExclusionsPreview(str, Enum):
    INSPECTOR_SERVICE_CREATE_EXCLUSIONS_PREVIEW = "InspectorService.CreateExclusionsPreview"

    __str__ = str.__str__


XAmzTargetCreateExclusionsPreviewOrStr: TypeAlias = Annotated[
    XAmzTargetCreateExclusionsPreview | str, open_enum_validator(XAmzTargetCreateExclusionsPreview)
]
