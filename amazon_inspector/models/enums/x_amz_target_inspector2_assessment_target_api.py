from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInspector2AssessmentTargetApi(str, Enum):
    INSPECTOR_SERVICE_CREATE_ASSESSMENT_TARGET = "InspectorService.CreateAssessmentTarget"

    __str__ = str.__str__


XAmzTargetInspector2AssessmentTargetApiOrStr: TypeAlias = Annotated[
    XAmzTargetInspector2AssessmentTargetApi | str, open_enum_validator(XAmzTargetInspector2AssessmentTargetApi)
]
