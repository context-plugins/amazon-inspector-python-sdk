from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetInspector2OperationsApi(str, Enum):
    INSPECTOR_SERVICE_PREVIEW_AGENTS = "InspectorService.PreviewAgents"

    __str__ = str.__str__


XAmzTargetInspector2OperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetInspector2OperationsApi | str, open_enum_validator(XAmzTargetInspector2OperationsApi)
]
