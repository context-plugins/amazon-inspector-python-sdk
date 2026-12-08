from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAssessmentTemplates(str, Enum):
    INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TEMPLATES = "InspectorService.DescribeAssessmentTemplates"

    __str__ = str.__str__


XAmzTargetDescribeAssessmentTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAssessmentTemplates | str, open_enum_validator(XAmzTargetDescribeAssessmentTemplates)
]
