from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAssessmentTargets(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TARGETS = "InspectorService.DescribeAssessmentTargets"

    __str__ = str.__str__


XAmzTargetDescribeAssessmentTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAssessmentTargets | str, open_enum_validator(XAmzTargetDescribeAssessmentTargets)
]
