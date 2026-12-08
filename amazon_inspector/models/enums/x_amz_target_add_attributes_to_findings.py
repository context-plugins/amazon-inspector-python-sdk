from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddAttributesToFindings(str, Enum):
    INSPECTOR_SERVICE_ADD_ATTRIBUTES_TO_FINDINGS = "InspectorService.AddAttributesToFindings"

    __str__ = str.__str__


XAmzTargetAddAttributesToFindingsOrStr: TypeAlias = Annotated[
    XAmzTargetAddAttributesToFindings | str, open_enum_validator(XAmzTargetAddAttributesToFindings)
]
