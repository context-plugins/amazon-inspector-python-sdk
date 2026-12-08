from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssessmentRuns(str, Enum):
    INSPECTOR_SERVICE_LIST_ASSESSMENT_RUNS = "InspectorService.ListAssessmentRuns"

    __str__ = str.__str__


XAmzTargetListAssessmentRunsOrStr: TypeAlias = Annotated[
    XAmzTargetListAssessmentRuns | str, open_enum_validator(XAmzTargetListAssessmentRuns)
]
