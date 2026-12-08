from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAssessmentRuns(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_RUNS = "InspectorService.DescribeAssessmentRuns"

    __str__ = str.__str__


XAmzTargetDescribeAssessmentRunsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAssessmentRuns | str, open_enum_validator(XAmzTargetDescribeAssessmentRuns)
]
