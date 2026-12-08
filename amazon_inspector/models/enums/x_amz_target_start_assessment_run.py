from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartAssessmentRun(str, Enum):
    INSPECTOR_SERVICE_START_ASSESSMENT_RUN = "InspectorService.StartAssessmentRun"

    __str__ = str.__str__


XAmzTargetStartAssessmentRunOrStr: TypeAlias = Annotated[
    XAmzTargetStartAssessmentRun | str, open_enum_validator(XAmzTargetStartAssessmentRun)
]
