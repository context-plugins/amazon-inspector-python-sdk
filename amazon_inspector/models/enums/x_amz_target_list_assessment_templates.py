from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssessmentTemplates(str, Enum):
    INSPECTOR_SERVICE_LIST_ASSESSMENT_TEMPLATES = "InspectorService.ListAssessmentTemplates"

    __str__ = str.__str__


XAmzTargetListAssessmentTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetListAssessmentTemplates | str, open_enum_validator(XAmzTargetListAssessmentTemplates)
]
