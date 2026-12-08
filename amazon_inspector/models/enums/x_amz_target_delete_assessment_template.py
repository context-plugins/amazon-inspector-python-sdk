from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAssessmentTemplate(str, Enum):
    INSPECTOR_SERVICE_DELETE_ASSESSMENT_TEMPLATE = "InspectorService.DeleteAssessmentTemplate"

    __str__ = str.__str__


XAmzTargetDeleteAssessmentTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAssessmentTemplate | str, open_enum_validator(XAmzTargetDeleteAssessmentTemplate)
]
