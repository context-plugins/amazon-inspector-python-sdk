from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssessmentTargets(str, Enum):
    INSPECTOR_SERVICE_LIST_ASSESSMENT_TARGETS = "InspectorService.ListAssessmentTargets"

    __str__ = str.__str__


XAmzTargetListAssessmentTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetListAssessmentTargets | str, open_enum_validator(XAmzTargetListAssessmentTargets)
]
