from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAssessmentTarget(str, Enum):
    INSPECTOR_SERVICE_UPDATE_ASSESSMENT_TARGET = "InspectorService.UpdateAssessmentTarget"

    __str__ = str.__str__


XAmzTargetUpdateAssessmentTargetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAssessmentTarget | str, open_enum_validator(XAmzTargetUpdateAssessmentTarget)
]
