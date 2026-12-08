from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAssessmentTarget(str, Enum):
    INSPECTOR_SERVICE_DELETE_ASSESSMENT_TARGET = "InspectorService.DeleteAssessmentTarget"

    __str__ = str.__str__


XAmzTargetDeleteAssessmentTargetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAssessmentTarget | str, open_enum_validator(XAmzTargetDeleteAssessmentTarget)
]
