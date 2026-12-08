from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAssessmentReport(str, Enum):
    INSPECTOR_SERVICE_GET_ASSESSMENT_REPORT = "InspectorService.GetAssessmentReport"

    __str__ = str.__str__


XAmzTargetGetAssessmentReportOrStr: TypeAlias = Annotated[
    XAmzTargetGetAssessmentReport | str, open_enum_validator(XAmzTargetGetAssessmentReport)
]
