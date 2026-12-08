from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveAttributesFromFindings(str, Enum):
    INSPECTOR_SERVICE_REMOVE_ATTRIBUTES_FROM_FINDINGS = "InspectorService.RemoveAttributesFromFindings"

    __str__ = str.__str__


XAmzTargetRemoveAttributesFromFindingsOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveAttributesFromFindings | str, open_enum_validator(XAmzTargetRemoveAttributesFromFindings)
]
