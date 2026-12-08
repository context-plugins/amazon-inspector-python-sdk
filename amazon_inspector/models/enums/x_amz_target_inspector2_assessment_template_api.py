from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInspector2AssessmentTemplateApi(str, Enum):
    INSPECTOR_SERVICE_CREATE_ASSESSMENT_TEMPLATE = "InspectorService.CreateAssessmentTemplate"

    __str__ = str.__str__


XAmzTargetInspector2AssessmentTemplateApiOrStr: TypeAlias = Annotated[
    XAmzTargetInspector2AssessmentTemplateApi | str, open_enum_validator(XAmzTargetInspector2AssessmentTemplateApi)
]
