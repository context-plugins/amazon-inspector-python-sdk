from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFindings(str, Enum):
    INSPECTOR_SERVICE_LIST_FINDINGS = "InspectorService.ListFindings"

    __str__ = str.__str__


XAmzTargetListFindingsOrStr: TypeAlias = Annotated[
    XAmzTargetListFindings | str, open_enum_validator(XAmzTargetListFindings)
]
