from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssessmentRunAgents(str, Enum):
    INSPECTOR_SERVICE_LIST_ASSESSMENT_RUN_AGENTS = "InspectorService.ListAssessmentRunAgents"

    __str__ = str.__str__


XAmzTargetListAssessmentRunAgentsOrStr: TypeAlias = Annotated[
    XAmzTargetListAssessmentRunAgents | str, open_enum_validator(XAmzTargetListAssessmentRunAgents)
]
