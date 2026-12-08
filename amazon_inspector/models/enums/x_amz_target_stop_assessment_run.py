from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopAssessmentRun(str, Enum):
    INSPECTOR_SERVICE_STOP_ASSESSMENT_RUN = "InspectorService.StopAssessmentRun"

    __str__ = str.__str__


XAmzTargetStopAssessmentRunOrStr: TypeAlias = Annotated[
    XAmzTargetStopAssessmentRun | str, open_enum_validator(XAmzTargetStopAssessmentRun)
]
